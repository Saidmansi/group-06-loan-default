# Baseline runs

Transcribed from [the team's results](../baseline%20reproduction%20results). The supplied record has no expected interval from the original README.txt. The observed range was 86.36% to 88.56%.

| Run | Accuracy | Inside the instructor's range? |
| --- | ---: | --- |
| 1 | 86.36% | Unverified |
| 2 | 86.47% | Unverified |
| 3 | 88.34% | Unverified |
| 4 | 88.56% | Unverified |
| 5 | 86.80% | Unverified |
| Mean | 87.31% | |

## Reproduction notes

The saved reproduction still refers to /home/student/loans/06_credit_default.csv. The team did not record the exact local path used for these five runs. The Phase 2 refactor reads data/raw/06_credit_default.csv from the project root.

The notebook chooses a new 30% test sample on each restart. The forest also samples rows and features when it grows each tree. Neither operation had a random seed, so even a run on the same file could give a different score.
