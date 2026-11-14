# Validation 0.2.0-beta.7

Contrôles réalisés le 14 novembre 2026 pour préparer le tag `v0.2.0-beta.7`.

## Périmètre

Le correctif d'exécution repris depuis l'installation existante modifie uniquement
le message de l'erreur backend HTTP 404 sur l'export des règles. Le manifeste
annonce beta.7. Les scripts de commande, la sonde et l'interface sont identiques
à la beta.6 locale. Un test de régression et la documentation de publication
complètent cette reprise.

## Environnement et résultats

- Hôte Windows, tests exécutés sous Debian GNU/Linux 13 dans WSL2 3.0.5.0,
  noyau 6.18.58.1-microsoft-standard-WSL2.
- Python 3.13.5 et Node 24.22.1 ; API et cibles HTTP simulées sur des ports
  loopback jetables.
- `python3 -B -m unittest discover -s tests -v` : **35 tests réussis**.
- `node tests/test_ui.cjs` : syntaxe, contrat UI et garde-fous réussis.
- `git diff --check` : réussi.

Le nouveau test vérifie l'état `absent`, la mention de `/api/share-access`,
l'indication de capacité requise dans le cœur, et la conservation de l'inventaire
sans protection supposée. Les autres tests couvrent notamment les révisions,
l'héritage, les réponses sans secrets et les requêtes anonymes sans redirection.

## Observation de l'installation existante

Lecture des fichiers du plugin installé : manifeste beta.7 et correctif backend
retrouvés, fichiers horodatés du 12 novembre 2026. Le cœur actif annonce
`1.39.0-beta.2-perso.2 (commit none, built unknown)`. Cet identifiant déclaratif
ne prouve pas le commit de compilation. Aucune mutation de cette instance n'a
été nécessaire à la publication Git.

## Limites

Cette passe ne recompile pas le cœur, ne réinstalle pas le plugin et ne reteste
pas les protections sur des sites réels. Elle n'inclut pas de nouvelle recette
navigateur, macOS, Safari, appareil mobile physique ou installation Windows native.
Les contrôles responsive de beta.6 restent des preuves historiques, pas des
tests rejoués pour beta.7. La correction du moteur et de l'action contextuelle
doit être validée séparément avec un cœur identifié précisément.
