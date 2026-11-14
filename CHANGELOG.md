# Notes de version

Les versions du plugin sont indépendantes de celles du cœur LERD. Les préversions
restent expérimentales. Les tags `v<version>` identifient le code publié.

## 0.2.0-beta.7 — 14 novembre 2026

Publication du correctif retrouvé dans une installation datée du 12 novembre.

### Correction

- **[Issue #1](https://github.com/Thibault-MTZ/lerd-access-sharing/issues/1)**
  (ancienne référence ACC-001) : le message backend d'absence de l'API nomme désormais
  `/api/share-access` et indique de vérifier cette capacité dans le cœur LERD.
  L'état `absent` et l'inventaire en lecture seule sont conservés. L'interface
  continue d'utiliser son diagnostic existant associé à cet état.
- Test de régression ajouté pour vérifier le diagnostic et la conservation
  de l'inventaire quand l'export des règles répond HTTP 404.
- Documentation actualisée et modèle de signalement de bug ajouté.

### Dépendance au cœur

Le remplacement d'un cœur personnalisé par une distribution dépourvue de
`/api/share-access` et de `ui.share_action` peut faire disparaître les protections
et leur action contextuelle. **Mettre à jour le plugin seul ne rétablit pas ces
capacités.** Un fichier de règles encore présent ne prouve pas leur application.
Voir le [correctif du plugin #1](https://github.com/Thibault-MTZ/lerd-access-sharing/issues/1)
et la [dépendance au cœur #2](https://github.com/Thibault-MTZ/lerd-access-sharing/issues/2).

### Validation

Voir le [rapport du 14 novembre](docs/VALIDATION-BETA7.md), avec environnement,
commandes, résultats et limites. Aucun changement du moteur de protection dans
cette version du plugin.

## 0.2.0-beta.6 — 5 novembre 2026

- Tableau recentré à quatre colonnes, recherche visible, filtres détaillés
  repliables, statuts plus lisibles et actions mobiles de 44 px.
- États distincts pour API absente, accès refusé, erreur de lecture et règles lues.
- Vérification anonyme explicite de l'adresse publiée d'une cible exacte,
  sans cookie, jeton ni suivi des redirections.
- Conservation de l'inventaire en cas d'erreur de lecture des protections.
- Validation historique : 34 tests Python, contrôles JavaScript et parcours
  synthétiques Chrome à 320, 390 et 1280 px. Ces contrôles visuels ne constituent
  pas une validation actuelle de toutes les versions du cœur.

## 0.2.0-beta.5 — 31 octobre 2026

- Typographie, couleurs et contrôles harmonisés avec le kit LERD.
- Libellés mobiles, cibles tactiles et présentation des erreurs améliorés.
- Installation native et compatibilité partielle vérifiées en labo WSL.
  Voir le [rapport historique](docs/VALIDATION-UX.md).
