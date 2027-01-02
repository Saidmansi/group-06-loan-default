# Loan default code review

Rows 1–12 follow the [team review](../Code_Review.md). Row 13 turns its conclusion about evaluation into a separate check. Cell numbers count the opening title as cell 0. Categories are A portability, B reproducibility, C data handling, D trust in the result and E maintainability.

| # | Cell | Category | What is wrong | Why it matters | Severity | Evidence | Proposed fix | Fix in phase | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 | A | The CSV path starts in a student's home directory. | Another machine cannot load the file. | Medium | /home/student/loans/ | Read a relative path from TOML. | 2 | Open 1 |
| 2 | 1 | A | The notebook imports plotting tools it never calls. | A missing optional package can prevent startup. | Low | No use of plt or np in the training cells. | Keep notebook packages in the development environment. | 2 | Open 2 |
| 3 | 2–6 | E | Every step relies on the previous cell. | It is hard to run one step in a test. | Medium | Loading through evaluation uses shared variables. | Give each step a function and expose run_pipeline. | 2 | Open 3 |
| 4 | 4–6 | E | Names like m and pr hide their contents. | A reader has to trace assignments to understand a score. | Low | m.predict produces pr. | Name the model and predictions explicitly. | 2 | Open 4 |
| 5 | 3–6 | E | The notebook gives little context for the transformations. | A maintainer could fit the same step twice. | Low | The preprocessing cell has no explanation. | Document the inputs, outputs and fit boundary. | 2 | Open 5 |
| 6 | 4 | E | Forest settings live in the training cell. | Changing an experiment requires editing code. | Medium | 300 trees, depth 15. | Read model settings from TOML. | 2 | Open 6 |
| 7 | 4 | B | The split and forest draw fresh random numbers. | A second run can change the result. | Medium | Five runs span 86.36% to 88.56%. | Set one seed for both operations. | 2 | Open 7 |
| 8 | 4 | B | The split ignores the class proportions. | The share of defaults can vary across runs. | Medium | No stratify argument. | Stratify the split by the target. | 2 | Open 8 |
| 9 | 3 | D | The full dataset supplies the income mean. | Test incomes affect the training values. | High | The fill happens before the split. | Fit imputation and encoding on the training rows. | 2 | Open 9 |
| 10 | 2–4 | C | An application can appear more than once. | A test row can have a training copy. | High | 30 duplicate rows. | Remove exact repeats before splitting and require unique IDs. | 2 | Open 10 |
| 11 | 3 | C | Spaces and case create extra region names. | Equivalent spellings get different feature columns. | Medium | 20 labels for four regions. | Strip spaces and standardize case. | 2 | Open 11 |
| 12 | 2–3 | C | Age and score include implausible codes. | A placeholder can look like a real extreme value. | High | Ages 0 and 150, scores 0 and 999. | Mask known codes and check the remaining values. | 2 | Open 12 |
| 13 | 5 | D | The headline accuracy hides missed defaults. | The majority class can dominate the score. | Medium | The proposal also asks for recall and F1. | Report default recall, F1, counts and majority accuracy. | 2 | Open 13 |
