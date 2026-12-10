# TD13 — Workflow CI en trois étapes

**Baptiste Jouve — Groupe G07-LMB**  
Dépôt : https://github.com/baptistejouve-gif/esilv-marketpulse-g07-LMB

## 1. Lint avec Ruff

Le workflow `ci.yml` vérifie le code avec `ruff check` et `ruff format --check`. Un import `os` inutilisé a provoqué l'erreur **F401**. Après correction, le lint repasse au vert.

[PR #40](https://github.com/baptistejouve-gif/esilv-marketpulse-g07-LMB/pull/40) · [Logs de l'échec](https://github.com/baptistejouve-gif/esilv-marketpulse-g07-LMB/actions/runs/48517212426/job/149050303178)

![Échec volontaire du lint](01_lint_echec.png)

**Question 1.** Pourquoi `ruff format --check .` et non `ruff format .` ?

L'option `--check` vérifie le formatage sans modifier les fichiers. Si le formatage est incorrect, la commande échoue et le développeur doit corriger le code avant le merge. Sans cette option, Ruff reformate directement les fichiers dans le runner.

## 2. Tests unitaires

Le job `test` dépend de `lint` (`needs: lint`). En remplaçant volontairement le `- 1` par `+ 1` dans `calculate_period_return`, les deux tests de rendement ont obtenu **210 % au lieu de 10 %** : 2 tests en échec et 6 réussis, avec le lint vert. Après correction, les 8 tests ont réussi. Les deux validations suivantes ont porté le total à 10 tests.

[PR #42](https://github.com/baptistejouve-gif/esilv-marketpulse-g07-LMB/pull/42) · [Logs de l'échec](https://github.com/baptistejouve-gif/esilv-marketpulse-g07-LMB/actions/runs/48521225758/job/149064239172)

![Lint vert et tests rouges](02_tests_echec.png)

**Question 2.** Pourquoi `def check_result():` pose-t-elle problème si la CI est verte ?

Par défaut, Pytest ne collecte pas une fonction nommée `check_result`. Le test peut donc ne jamais être exécuté, même si la CI réussit. Il faut la renommer `test_check_result()`.

## 3. Tag automatique et protection de main

Le workflow `release.yml` appelle `ci.yml`, puis exécute `scripts/next_version.sh` et crée un tag annoté si une nouvelle version est nécessaire. Le script est commité avec le mode exécutable `100755`. La branche `main` exige les checks `lint` et `test` de GitHub Actions.

**Question 3.** Pourquoi le job `version` utilise-t-il `fetch-depth: 0` ?

Le calcul SemVer nécessite l'historique complet et les tags pour identifier le dernier tag et les commits suivants. Les jobs de CI ont seulement besoin de l'état actuel du code.

**Question 4.** Pourquoi `release.yml` appelle-t-il `ci.yml` avec `uses:` plutôt que de laisser `ci.yml` tourner aussi sur `main` ?

Cela réutilise la même CI, évite une exécution indépendante en double sur `main` et permet au job `version` de dépendre de la réussite des contrôles (`needs: ci`). Aucun tag n'est créé si le lint ou les tests échouent.

### Scénario de validation

| PR | Modification | Résultat observé |
|---|---|---|
| [#43](https://github.com/baptistejouve-gif/esilv-marketpulse-g07-LMB/pull/43) | Installation du workflow Release | `v0.1.0` (anciens commits feat:) |
| [#44](https://github.com/baptistejouve-gif/esilv-marketpulse-g07-LMB/pull/44) | `feat: add a new function` | `v0.2.0` (MINOR) |
| [#45](https://github.com/baptistejouve-gif/esilv-marketpulse-g07-LMB/pull/45) | `fix: handle an edge case` | `v0.2.1` (PATCH) |
| [#46](https://github.com/baptistejouve-gif/esilv-marketpulse-g07-LMB/pull/46) | `docs: explain the CI in the README` | Job `tag` ignoré, aucun nouveau tag |
| [#47](https://github.com/baptistejouve-gif/esilv-marketpulse-g07-LMB/pull/47) | `fix: wrong result in a function` | CI rouge, merge bloqué, PR fermée sans merge |

Le premier tag a été créé dès l'installation du workflow, car l'historique contenait déjà des commits `feat:`. Le décalage des versions est prévu dans l'énoncé. Les trois tags ont été créés automatiquement.

[Tags du dépôt](https://github.com/baptistejouve-gif/esilv-marketpulse-g07-LMB/tags) · [Release PATCH réussie](https://github.com/baptistejouve-gif/esilv-marketpulse-g07-LMB/actions/runs/48525413766) · [Release docs : tag ignoré](https://github.com/baptistejouve-gif/esilv-marketpulse-g07-LMB/actions/runs/48526842994)

![Merge bloqué par les checks obligatoires](03_merge_bloque.png)

Toutes les étapes obligatoires sont réalisées. Le bonus MAJOR n'a pas été effectué.
