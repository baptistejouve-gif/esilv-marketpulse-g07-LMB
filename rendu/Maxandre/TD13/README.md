# Rendu TD13 — Maxandre

## Pull Requests et validation CI/CD
- **Lint & Tests unitaires (`ci/lint`, PR #48)** : configuration de `ruff` et ajout de 4 tests unitaires `pytest` sur `analytics.py`.
- **PR `feat:` (PR #55)** : ajout de `calculate_spread` → déclenchement automatique d'un incrément **MINOR**.
- **PR `fix:`** : validation des entrées `None` dans `calculate_spread` → déclenchement automatique d'un incrément **PATCH**.
- **PR `docs:`** : mise à jour de `README.md` → job `tag` ignoré (*Skipped*).
- **PR `fix:` avec calcul cassé (PR #58)** : échec de `pytest` (`AssertionError`), merge bloqué par la protection de branche `main`.

## Captures incluses
- `01_lint_echec.png` : échec du job `lint` sur import inutilisé (`F401`).
- `02_tests_echec.png` : échec du job `test` suite au cassage volontaire du calcul.
- `03_merge_bloque.png` : blocage du bouton **Squash and merge** sur la PR #58.
