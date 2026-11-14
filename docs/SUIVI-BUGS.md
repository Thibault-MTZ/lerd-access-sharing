# Suivi des bugs

État au 14 novembre 2026. Les identifiants ci-dessous désignent les entrées de ce
document, pas des numéros d'issues GitHub.

| Référence | Problème | Statut | Version ou dépendance |
|---|---|---|---|
| ACC-001 | Le diagnostic backend HTTP 404 ne nommait pas la capacité à vérifier dans le cœur | Corrigé et couvert par un test de régression | Plugin 0.2.0-beta.7 |
| CORE-001 | Après remplacement du cœur personnalisé, action de protection absente et API de règles indisponible | Dépendance au cœur, ouverte pour la compatibilité officielle | Le plugin seul ne peut pas rétablir ces fonctions |

## ACC-001 — Diagnostic de capacité absente

Reproduction isolée : un serveur local simulé expose l'inventaire des sites, puis
répond 404 à l'export `/api/share-access?export=1`.

Résultat attendu : `native_policy` lève une erreur d'état `absent` qui nomme le
contrat requis. `bin/shares` conserve l'inventaire, rapporte
`native_access_available: false` et n'invente aucune règle de protection.

Preuve automatisée :
`tests/test_verification.py::VerificationTests.test_missing_api_names_required_core_capability`.
La correction porte sur le message backend ; l'interface affiche déjà un message
d'indisponibilité selon l'état `absent`.

## CORE-001 — Régression lors d'un changement de distribution du cœur

Incident retrouvé après passage d'un cœur personnel 1.38.0-perso.1 à une base
1.39.0-beta.2 (fdcd4bfa) sans les extensions de protection. Le correctif
d'intégration repose sur le report de ces extensions dans un cœur personnalisé.

Le 14 novembre, l'instance inspectée annonce 1.39.0-beta.2-perso.2, sans identifiant
de commit intégré au binaire. Cette observation ne suffit pas à certifier sa
provenance ni à valider les protections de bout en bout.

Pour clore la compatibilité d'une distribution : identifier le commit exact,
vérifier l'API, l'action contextuelle et l'application des règles sur des cibles
jetables, notamment le port public direct. La présence des règles sur disque ou
du numéro de version du plugin ne remplace pas ces contrôles.

## Signaler un nouveau bug

Utiliser le [formulaire d'issue](https://github.com/Thibault-MTZ/lerd-access-sharing/issues/new?template=bug_report.yml).
Indiquer les versions du plugin et du cœur, la distribution, les étapes, le
résultat attendu et celui observé. Pour un problème visuel, préciser navigateur,
thème et dimensions de la fenêtre. Masquer domaines privés, identifiants et jetons.
