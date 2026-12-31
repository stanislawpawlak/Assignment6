# Assignmnet6

## Project Description
A simple machine learning workflow (preprocessing, training, evaluation) on red wine quality data. The focus is on reproducibility: **Git** versions the code and metadata, and **DVC** versions the data and model and runs the pipeline.

## Project Structure
```text
├── data/
│   ├── raw/                 # winequality-red.csv (tracked by DVC)
│   └── processed/           # train/test split (DVC pipeline output)
├── models/                  # model.pkl (DVC pipeline output)
├── src/
│   ├── change_data.py
│   ├── preprocessor.py
│   └── train.py
├── dvc.yaml
├── dvc.lock
├── metrics.json
├── requirements.txt
└── README.md
```

## Dataset and Versions
Red Wine Quality dataset (originally from the UCI Machine Learning Repository): physicochemical properties and quality scores of red wines.

| Git tag | Description | Rows | Columns |
|---|---|---|---|
| `data-v1` | original dataset | 1599 | 12 |
| `data-v2` | duplicate rows removed (`src/change_data.py`) | 1359 | 12 |

## Installation
```bash
git clone https://github.com/stanislawpawlak/Assignment6.git
cd Assignment6
python3 -m venv .venv
source .venv/bin/activate      
pip install -r requirements.txt
```

## Downloading the Data
```bash
dvc pull
```

## Running the DVC Pipeline
```bash
dvc dag      # show pipeline structure
dvc repro    # run the pipeline
```

| Stage | Script | What it does |
|---|---|---|
| `preprocess` | `src/preprocessor.py` | splits raw data into train and test sets |
| `train` | `src/train.py` | trains and evaluates the model (`random_state=5`), saves `models/model.pkl` and `metrics.json` |

Differences between executions:
- **First run:** both stages are executed.
- **Run without changes:** both stages are skipped, because dependencies and outputs match `dvc.lock`.
- **Run after modifying the input dataset:** `preprocess` is executed again, followed by `train`, because its inputs changed.

## Git and DVC Usage

### Git
- `git init`, `git add`, `git commit`, `git push`: versioning code, configuration and DVC metadata.
- Branches: `main`, `dev`, `feature1`, `feature2`.
  - `feature1`: moved `change_data.py` to `src/` and made it print the dataset shape after removing duplicates.
  - `feature2`: added the first version of the README.
  - Both were merged into `dev`, and `dev` was merged into `main`.
- `git tag`: `data-v1`, `data-v2`, `experiment-v1`, `experiment-v2`.
- `git checkout`, `git clone`: restoring and verifying previous versions.

### DVC
- `dvc init`, `dvc remote add`: initialization and remote storage configuration.
- `dvc add`: tracking the dataset.
- `dvc push`, `dvc pull`: uploading and downloading data and models.
- `dvc checkout`: restoring files that match the current Git version.
- `dvc repro`, `dvc dag`: running and inspecting the pipeline.

## Restoring and Reproducing Experiments
In a freshly cloned repository (see Installation):
```bash
git checkout experiment-v1
dvc pull
dvc repro --force
cat metrics.json

git checkout experiment-v2
dvc pull
dvc repro --force
cat metrics.json
```

## Comparison of Results

| Experiment | Dataset | Commit | Accuracy | Precision |
|---|---|---|---|---|
| `experiment-v1` | `data-v1` | `8f19d82` | 0.7438 | 0.7442 |
| `experiment-v2` | `data-v2` | `66d5b7d` | 0.6176 | 0.5863 |

The results are lower on `data-v2`. A likely reason is that in `data-v1` identical rows could appear in both the train and test sets, which inflated the scores.

## Evidence of Reproduction
Both experiments were restored in a new directory (`project-repro`) and re-executed with `dvc repro --force`. The reproduced metrics were identical to the original ones.
