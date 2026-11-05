"""Observation anonyme de la racine d'un partage publié déclaré par LERD."""
from datetime import datetime, timezone
import http.client
import re
import ssl
from urllib.parse import urlsplit

from access_sharing import ReadError, read_native, safe_url
from native_policy import PolicyError, identity, native_policy


def published_target(site, branch, environ):
    inventory = read_native(environ)
    matches = [row for row in inventory['shares']
               if row['project'] == site and (
                   (branch and row['kind'] == 'worktree' and branch == row['branch'])
                   or (not branch and row['kind'] == 'site'))]
    if len(matches) != 1 or matches[0]['visibility'] != 'public' or matches[0]['paused']:
        raise ReadError('Cette cible ne possède plus de partage public actif.')
    url = safe_url(matches[0]['url'])
    if not url:
        raise ReadError('LERD ne fournit pas d’adresse de partage utilisable.')
    parsed = urlsplit(url)
    try:
        port = parsed.port
    except ValueError:
        raise ReadError('Port du partage invalide.') from None
    if (parsed.path not in ('', '/') or not parsed.hostname.isascii()
            or not re.fullmatch(r'[A-Za-z0-9.:-]+', parsed.hostname)
            or port == 0):
        raise ReadError('Adresse de partage non reconnue.')
    return parsed


def observe(target, timeout=4):
    connection_type = http.client.HTTPSConnection if target.scheme == 'https' else http.client.HTTPConnection
    connection = connection_type(target.hostname, target.port, timeout=timeout)
    try:
        connection.request('HEAD', '/')
        with connection.getresponse() as response:
            challenges = response.headers.get_all('WWW-Authenticate', [])
            basic = response.status == 401 and any(
                re.match(r'^\s*Basic(?:\s|$)', value, re.I) for value in challenges)
            return response.status, basic, None
    except TimeoutError:
        return None, False, 'Délai de réponse dépassé.'
    except ssl.SSLError:
        return None, False, 'Connexion TLS non validée.'
    except (OSError, http.client.HTTPException, ValueError):
        return None, False, 'Connexion ou réponse HTTP illisible.'
    finally:
        connection.close()


def expectation(policy):
    if policy is None:
        return 'Règle non lue. Le résultat HTTP seul ne permet pas de la déterminer.'
    denial = policy['denial_status']
    descriptions = {
        'closed': f'Refus HTTP {denial} attendu.',
        'public': 'La règle laisse passer la requête anonyme. L’application peut encore la refuser.',
        'password': 'Défi HTTP 401 Basic attendu pour la sonde anonyme.',
        'ip': f'Accès selon l’IP vue par LERD. Refus HTTP {denial} si elle est hors des réseaux autorisés.',
        'ip_and_password': f'Défi 401 Basic si l’IP est autorisée, sinon refus HTTP {denial}.',
        'ip_or_password': 'Accès si l’IP est autorisée, sinon défi 401 Basic.',
    }
    result = descriptions[policy['mode']]
    if policy['rate']['requests_per_second'] > 0:
        result += ' Un dépassement de la limite peut produire HTTP 429.'
    return result


def verify_access(data, environ=None):
    if not isinstance(data, dict) or set(data) != {'site', 'branch'}:
        raise ReadError('Indiquez uniquement le projet et la branche LERD.')
    site = identity(data['site'], 'Projet')
    branch = identity(data['branch'], 'Branche', True)
    # La seule destination vient de l'inventaire relu pour cette action.
    target = published_target(site, branch, environ)
    try:
        policy = native_policy(site, branch, environ=environ)
    except PolicyError:
        policy = None
    status, basic, error = observe(target)
    if error:
        observation = error
    elif status in (300, 301, 302, 303, 307, 308):
        observation = 'Réponse de redirection observée, destination non suivie.'
    elif basic:
        observation = 'Défi Basic observé sur ce trajet.'
    elif status == 401:
        observation = 'Authentification demandée, défi Basic non identifié.'
    else:
        observation = 'Réponse reçue pour HEAD / depuis cet hôte.'
    return {
        'site': site, 'branch': branch, 'url': target.geturl(),
        'source': 'Hôte LERD, vers l’adresse publiée', 'method': 'HEAD',
        'observed_at': datetime.now(timezone.utc).isoformat(timespec='seconds'),
        'http_status': status, 'observation': observation, 'expected': expectation(policy),
    }
