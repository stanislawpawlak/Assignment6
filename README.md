# Wine Quality – Git & DVC

## Project Description
A simple machine learning workflow on the Wine Quality (Red) dataset, focused on code versioning with Git and data versioning with DVC.

## Dataset Versions
The dataset describes physicochemical properties and quality scores of red wines.

| Tag | Description | Rows |
|---|---|---|
| `data-v1` | original dataset | 1599 |
| `data-v2` | duplicates removed | 1359 |

## Installation
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Downloading the Data
```bash
dvc pull
```

## Restoring Dataset Versions
```bash
git checkout data-v1   # or data-v2
dvc checkout
```

## Git and DVC Usage
Git tracks the source code, configuration and DVC metadata. DVC manages the dataset and stores it in remote storage. Development uses `main`, `dev` and feature branches.
