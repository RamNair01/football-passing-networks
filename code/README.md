# Analysis workflow

Run notebooks from this directory's `notebooks/` subdirectory so their original relative paths resolve correctly.

| Notebook | Purpose |
| --- | --- |
| `01_collect_statsbomb.ipynb` | Download and process StatsBomb match-event data. |
| `02_collect_clubelo.ipynb` | Retrieve ClubElo team ratings. |
| `03_collect_fixtures.ipynb` | Construct non-league fixture data for rest-day controls. |
| `04_construct_dataset.ipynb` | Merge intermediate sources into the analysis dataset. |
| `05_exploratory_analysis.ipynb` | Produce exploratory descriptive analysis. |
| `06_fixed_effects_estimation.ipynb` | Estimate the fixed-effects models. |

`data/processed/final_dataset.csv` is the analysis-ready input for the final two notebooks. The other data directories contain raw or intermediate material and are excluded from the public repository.
