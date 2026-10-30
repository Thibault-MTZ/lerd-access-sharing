# Harmonisation native — 31 octobre 2026

Version **0.2.0-beta.5**, installée sur l'instance personnelle d'intégration.
Référence : guide officiel
[Looking like lerd](https://github.com/lerd-env/lerd/blob/main/docs/features/plugins.md#looking-like-lerd),
consulté le 31 octobre 2026, et kit du cœur personnel compatible.

## Changements

- Typographie, titres, badges et contrôles desktop fournis par le kit injecté par LERD.
- Couleurs issues des variables natives ; remplacement du jeton absent `--lerd-bg`
  par `--lerd-card`. Aucun thème, police externe ou synchronisation de thème ajouté.
- Adaptation tactile : cibles de 44 px et champs de 16 px sur écran étroit ou
  pointeur grossier. Il s'agit d'une adaptation du plugin, pas d'une exigence LERD.
- Libellés de tri et de vue visibles et groupés avec leur contrôle sur mobile.
- Phrases longues du statut et de l'avertissement en texte normal, badges réservés
  aux indications courtes. Confirmation et contrôle de révision conservés.
- Échec initial de lecture : compteur « État indisponible », sans tableau vide
  ni mention « Chargement… » persistante. Actualisation toujours disponible.

## Validation réalisée

| Environnement | Version vérifiée | Utilisation réelle |
|---|---|---|
| Poste de développement | Windows 11 Professionnel pour les Stations de travail, build 26300 | Sources, Git, contrôles Node |
| Node.js Windows | 24.22.1 | Syntaxe et contrat UI |
| WSL2 | Debian 13, noyau 6.18.54.1-microsoft-standard-WSL2 | 27 tests Python, Python 3.13.5 |
| Navigateur | Chrome Windows 156.0.8078.74 | Prévisualisation fictive et intégration réelle |
| Hôte d'intégration | Proxmox VE 9.2.25, noyau 7.0.14-25-pve | Hébergement LXC |
| Conteneur d'intégration | Debian 13.7, Python 3.13.5 | Installation et exécution du plugin |
| Cœur installé | 1.38.0-beta.3-share-access.5, commit f088cd5 | API natives et kit visuel |
| Sources du cœur utilisées pour la prévisualisation | Branche feature/share-access, commit 13b0986 | Lecture du kit et de la procédure d'installation |
| macOS / Safari / iOS physique | Non testés | Aucune compatibilité validée par cette livraison |

Le plugin est constitué de Python et JavaScript interprétés : aucun binaire à
compiler pour cette modification. **Le cœur LERD n'a pas été recompilé dans WSL**.
Les tests WSL Debian seuls ne prouvent pas une installation complète du cœur.
Une installation officielle indépendante sous Ubuntu WSL a ensuite été réalisée,
comme détaillé ci-dessous ; elle ne constitue pas une compilation du fork.
Le kit local et le cœur déployé ont des commits différents ; le rendu déployé a
été contrôlé séparément, sans assimiler les deux environnements.

- 27 tests Python réussis sous WSL Debian (`python3 -B -m unittest discover -s tests -v`).
- Contrôles JavaScript `node tests/test_ui.cjs` et `git diff --check` réussis.
- Chrome : inspection de l'installation existante sans enregistrer de politique.
- Prévisualisation locale avec le kit natif, iframe sandboxée et API fictive sans
  connexion à une instance LERD : thèmes clair, sombre et accent alternatif ;
  largeurs 320, 390, 768 et 1280 px, sans débordement horizontal du corps mesuré.
- Parcours fictif : ouverture de protection, passage du compte au filtrage réseau,
  résumé et confirmation, retour au formulaire puis annulation ; actions visibles
  dans les dialogues à 320 et 390 px. Aucun enregistrement envoyé.
- Recherche sans résultat, inventaire vide, erreur API et protection indisponible.
- Revue statique complémentaire de la typographie et du responsive.
- Intégration réelle : 17 projets / 24 cibles, recherche et actualisation,
  ouverture/annulation d'une politique sans enregistrement. À 390 px : largeur
  utile 375 px et scrollWidth 375 px, cartes actives, boutons 44 px ; actions du
  formulaire dans le viewport. Sur ordinateur : corps 13 px, titre 16 px,
  boutons 28 px, conformément au kit natif.
- Cycle natif `lerd plugin install`, `remove`, `install`, `list` réussi avec le
  binaire installé dans des répertoires XDG jetables ; fichiers installés vérifiés.
  Ce test isolé portait encore le numéro beta.4 avec les corrections UX.
- Puis réinstallation native réelle beta.5 sous l'utilisateur applicatif :
  `lerd plugin remove lerd-access-sharing`, `lerd plugin install <dossier préparé>`,
  `lerd plugin list`. Résultat : beta.5 chargée, 21 fichiers comparés au paquet,
  règles de partage identiques avant/après, sauvegarde et retour arrière conservés.
  Chrome rechargé après réinstallation : 17 projets / 24 cibles affichés.
  Aucun redémarrage du cœur ou des sites, aucune publication au catalogue.

Les fichiers exécutables et le manifeste livrés correspondent au contenu du
commit de livraison ; ce rapport a été complété après installation. Le paquet
installé contient donc la rédaction du rapport antérieure à ce dernier constat.

## Limites et prochaine validation

### Compatibilité avec les distributions du cœur

Vérification du 31 octobre 2026 via les releases et l'arbre Git officiels :

| Cœur LERD | Preuve disponible | Conclusion |
|---|---|---|
| Stable officielle v1.37.1, commit b429ef4521699b24b3d48379469fe6cc81cce02d | Sources sans système plugins ; binaire Linux exécuté sous Ubuntu WSL, `plugin list` renvoie commande inconnue | Incompatible avec ce plugin ; pile complète de la stable non installée |
| Bêta officielle v1.38.0-beta.3, commit 9891171981b84f9bd6b49f9862705216e5719153 | Installation réelle Ubuntu WSL, cycle natif plugin et projet PHP jetable | Inventaire testé ; protections indisponibles et application bloquée, compatibilité partielle |
| Fork v1.38.0-beta.3-share-access.5, commit f088cd5 | Installation native et contrôles d'intégration décrits ci-dessus | Seule distribution validée en intégration pour cette livraison |

Sources : [stable officielle](https://github.com/lerd-env/lerd/releases/tag/v1.37.1),
[arbre de la stable](https://github.com/lerd-env/lerd/tree/b429ef4521699b24b3d48379469fe6cc81cce02d),
[bêta officielle](https://github.com/lerd-env/lerd/releases/tag/v1.38.0-beta.3).
Le passage de l'instance d'intégration à la stable n'a pas été effectué : il ne
permettrait pas de tester le plugin et retirerait les capacités natives dont ses
protections dépendent. Une future stable comprenant le système de plugins devra être testée
sur des projets jetables avant toute modification d'une instance utilisée.

### Installation indépendante Ubuntu WSL

Le 31 octobre 2026 : Ubuntu 24.04.5 LTS dédiée sous WSL2 3.0.4.0, noyau
6.18.54.1-microsoft-standard-WSL2 ; Podman rootless 4.9.3, systemd,
Python 3.12.3, Node 22.23.4, PHP-FPM 8.5. Binaire officiel Linux amd64
v1.38.0-beta.3 et archives de distribution vérifiés par SHA256.
Installation via `lerd bootstrap --system --skip-sudoers --user <utilisateur>`
puis `lerd install --dns localhost --unattended`. Mode HTTP `.localhost` ;
projet et paquet sur le disque Linux. Ce test ne couvre pas l'installateur
Windows, son intégration DNS/HTTPS ni macOS.

- `lerd doctor` : tous les contrôles réussis dans le shell interactif configuré
  par `lerd path:enable` (trois avertissements PATH dans le premier shell).
- Paquet du commit `409f1e8` : install/remove/install/list natifs réussis.
- 27 tests Python et `node tests/test_ui.cjs` réussis dans cette distribution.
- Projet PHP synthétique lié via `lerd link`, réponse HTTP attendue avant et
  après réinstallation du plugin, aucune base ni projet réel utilisé.
- Chrome Windows : inventaire vide puis un projet/une cible, actualisation,
  dépliage ; à 390 × 844 px, largeur utile et scrollWidth de l'iframe : 375 px.
- Protection : message d'indisponibilité et bouton d'examen désactivé.
  Le cœur affiche aussi une notification d'échec du plugin. La colonne affiche
  un tiret et le formulaire reste visible : expérience à clarifier avant une
  proposition publique. Aucune règle appliquée ; l'option « Fermé » par défaut
  dans ce formulaire indisponible ne constitue pas une protection effective.

Cette vérification valide l'inventaire sur la bêta officielle, pas les fonctions
de protection du fork ni l'ensemble des parcours réseau. Les prochaines matrices
utilisent le même commit de plugin face à des versions précises du cœur ; les
canaux stable/bêta du cœur n'imposent pas deux branches du plugin.

La prévisualisation ne remplace pas une installation sur un cœur compatible : elle
ne valide ni le proxy, ni l'application effective des protections, ni l'intégration
complète de l'action contextuelle. Accent alternatif synthétique : tous les thèmes
personnalisés et leurs contrastes n'ont pas été audités. Aucun test sur appareil iOS
physique, lecteur d'écran ou audit exhaustif clavier/contraste réalisé.

Avant livraison : version précise, sauvegarde de la copie installée, rollback limité
au plugin, règles actuelles conservées, puis validation dans le tableau de bord.
Un push ne met pas à jour une installation existante.
