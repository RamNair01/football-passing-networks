# Passing networks and second-half expected goals in European football

This repository contains the analysis for my MSc Econometrics thesis. I study whether a team's first-half passing network is associated with its expected goals in the second half.

The sample covers 1,826 matches in the 2015/16 Premier League, La Liga, Bundesliga, Serie A, and Ligue 1. It contains 3,646 team-match observations after observations without pre-match Elo ratings are removed. I estimate team fixed-effects models with standard errors clustered by team and match.

The written thesis is available as [MSc_Thesis.pdf](MSc_Thesis.pdf).

## Repository contents

```text
code/
├── data/
│   ├── processed/          # final analysis-ready dataset
│   └── team_elo_name_mapping.json
├── notebooks/              # data construction, descriptive analysis, estimation
└── data/fixtures/scrapers/ # scripts for non-league fixture data
```

The numbered notebooks follow the analysis from data collection to estimation. `helpers_statsbomb.py` and `helpers_elo.py` remain in `code/notebooks/` because the notebooks import them from that directory. See [code/README.md](code/README.md) for the notebook sequence.

## Run the analysis

Create a Python environment, install the packages, and work from `code/notebooks/`:

```bash
python -m pip install -r requirements.txt
cd code/notebooks
```

The supplied dataset allows the final analysis to run without downloading source data. Run the following notebooks in order:

1. `05_exploratory_analysis.ipynb`
2. `06_fixed_effects_estimation.ipynb`

The earlier notebooks document the construction of the dataset. They access external sources and produce raw or intermediate files that are not included here.

## Data sources

- [StatsBomb Open Data](https://github.com/statsbomb/open-data) supplies event and match data.
- [ClubElo](http://clubelo.com/) supplies pre-match team ratings.
- Wikipedia fixture pages supply dates for non-league matches used to calculate rest-day controls.

### StatsBomb attribution

[![StatsBomb logo](assets/statsbomb-logo.jpg)](https://statsbomb.com/)

The repository includes the analysis-ready dataset but not raw extracts or intermediate per-team files. Use of the source data remains subject to the terms set by each provider.

## Use

This repository is a portfolio record of the thesis analysis. No licence is granted for reuse of the code or data.
