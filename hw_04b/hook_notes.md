1. Ruff fixed the unused import (F401) itself.
2. It only reported the bare except (E722) and the mutable default (B006).
3. After the first failed attempt, `git status` showed scratch.py as staged *and*
   modified (`AM`): ruff's fix is in the working file but not in the index, so it
   has to be added again.
