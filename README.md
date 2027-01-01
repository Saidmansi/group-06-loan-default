# group-NN-topic

> Replace this text and every line marked with `...` before you submit Phase (1).

## Team

| Name | GitHub username | Role in the project |
| Abdallah Ayyad | Abdallahayyad | Data Analysis| 
| Said Mansi | Saidmansi | Leader |
| Abdallah Abu Zarour| Abdallahzarour | Data Analysis |
| ... | ... | ... |

## Project

- **Starter notebook:** ...
- **What it predicts:** ... (one sentence)
- **Python version:** ... (run `python --version`)

## Repository layout

| Folder or file | Contents |
| --- | --- |
| `data/raw/` | The original dataset. Never edited. |
| `notebooks/original/` | The starter notebook. Never edited. |
| `notebooks/` | Your own notebooks: reproduction and review experiments. |
| `docs/` | Baseline runs, code review and proposal. |
| `src/`, `tests/` | Empty for now. |
| `AI_USE.md` | Every use of AI tools, and how you checked it. |

## How to set up the environment

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Setup
```
python -m venv .venv
source .venv/bin/activate          # Windows (Git Bash): source .venv/Scripts/activate
pip install -r requirements-dev.txt
```

## Run the pipeline
```
python -m src.train
```

## Run the tests
```
python -m pytest --cov=src
```
