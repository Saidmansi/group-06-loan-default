# AI use log

Record every use of an AI tool. Update this file as you work, not at the end.
If you did not use any AI tool so far, write "No AI tools used" under the table.

| Date | Who | Tool | What I asked | What I used from the answer | How I checked it (test, metric, run) |
| --- | --- | --- | --- | --- | --- |
| ... | ... | ... | ... | ... | ... |
# AI use

Fill in or correct every line marked with [ ] before the tag. Write only what is true.

## Tools used

| Tool | Used for | Phase 1 step |
|------|----------|--------------|
| Claude (Anthropic) | Explaining Git and GitHub steps (branches, pull requests, tags) | 1, 2, 6 |
| Claude (Anthropic) | Profiling the dataset (missing values, duplicates, invalid values, class balance) | 4 |
| Claude (Anthropic) | Drafting the findings table in `docs/code_review.md` and the code of `notebooks/02_review_experiments.ipynb` | 4 |
| Claude (Anthropic) | Drafting `docs/baseline_runs.md` from our five recorded runs | 3 |

## How we checked the output

- [ ] We re-ran `notebooks/02_review_experiments.ipynb` ourselves and the numbers in `docs/code_review.md` match.
- [ ] We checked each data problem with our own `df.isna().sum()`, `df.duplicated().sum()`, `df.describe()` and `df['region'].value_counts()`.
- [ ] We read the starter notebook cell by cell and agree with each finding.
- [ ] The five Accuracy values in `docs/baseline_runs.md` are from our own runs.

## What we wrote or did ourselves

- Created the repository, the branches and the pull requests.
- Ran the starter notebook five times and recorded the Accuracy values.
- [ ] Wrote the proposal (`docs/proposal.pdf`).
- [ ] Other work done by hand (add it here).

## What AI got wrong or we changed

- [ ] Write one or two corrections you made to the AI output, or "none found".