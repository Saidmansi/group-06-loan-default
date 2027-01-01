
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
