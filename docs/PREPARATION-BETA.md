# Avant une proposition de bêta — 31 octobre 2026

La 0.2.0-beta.5 est une bêta personnelle testée, pas une version approuvée au catalogue.

## Nommage et version

Vérification des sources officielles le 31 octobre 2026 : le
[squelette](https://github.com/lerd-env/lerd/blob/main/internal/plugins/skeleton/plugin.yaml)
propose `version: 0.1.0`. Le
[validateur](https://github.com/lerd-env/lerd/blob/main/internal/plugins/manifest.go)
ne contraint pas ce champ à un format SemVer. Le choix `0.2.0-beta.5` est notre
convention de préversion, dans la continuité de beta.4, pas une exigence LERD.
Le nom respecte `^[a-z][a-z0-9-]*$` et doit correspondre au dossier du plugin.
`api_version: 1` désigne le contrat de manifeste ; `lerd: ">=1.38"` désigne la
compatibilité minimale avec le cœur, distincte de la version du plugin.

## Points à traiter

1. **Contrat du cœur** : `/api/share-access`, l'héritage avec révisions et
   `ui.share_action` dépendent du fork personnel. Clarifier ces capacités avec
   LERD avant de promettre leur disponibilité sur une version officielle.
   Tester aussi l'inventaire et le message d'indisponibilité sur le cœur officiel.
2. **Reproductibilité** : refaire compilation du cœur et installation dans un labo
   Linux propre ; noter commit, toolchain, commandes et résultats. Le cœur déjà
   installé ne constitue pas une preuve de compilation WSL pour cette livraison.
3. **Couverture** : tester onglet de site et action contextuelle, clavier, contrastes,
   changements concurrents, modes de protection et héritage sur cibles jetables.
   macOS reste non testé ; décider d'un périmètre Linux explicite ou le valider.
4. **Présentation** : préparer des captures fictives sans données privées ; relire
   les scripts et le JavaScript compact pour faciliter leur audit.

## Catalogue : contrôle officiel à refaire avant soumission

Les [conditions officielles](https://github.com/lerd-env/plugins/blob/main/SUBMITTING.md)
ont été consultées le 31 octobre 2026. Elles demandent notamment un dépôt public,
une licence, un README explicite, une compatibilité déclarée, du code source
auditable et au moins une capture pour une interface. La proposition référence
un commit complet ; chaque mise à jour est revue. Les modifications de l'état LERD
doivent passer par son API. Ce document prépare la revue : il n'est ni une
soumission ni une garantie d'acceptation. Aucune discussion externe n'a été envoyée.

## État actuel

Licence MIT, documentation française, pont natif, appels locaux et tests automatisés
présents. Pas de service système, binaire ou dépendance téléchargée par le plugin.
La priorité reste la compatibilité avec le cœur officiel, puis une validation
d'installation indépendante et une revue des accès sur des projets synthétiques.
