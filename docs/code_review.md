# Code review

Delete the two example rows and write your own findings. You need at least 12 findings,
with at least 2 in each category: A Portability, B Reproducibility, C Data handling,
D Trust in the result, E Maintainability. Back your three most serious findings with numbers
from `notebooks/02_review_experiments.ipynb`.

| # | Cell | Category | What is wrong | Why it matters | Severity | Evidence | Proposed fix | Fix in phase | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 | A | EXAMPLE: file path points to another person's computer | Notebook fails on any other machine (reliability) | Medium | FileNotFoundError on first run | Read the path from config.yaml | 2 | Open |
| 2 | 6 | E | EXAMPLE: test size 0.2 and 200 trees typed into the code | Cannot change settings without editing code (maintainability) | Low | Appears in 2 cells | Move to config.yaml | 2 | Open |
