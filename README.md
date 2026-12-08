# Personality and Drug Use

This project examines whether Big Five personality traits, impulsivity and sensation seeking predict use of hallucinogens (LSD, mushrooms) differently from use of alcohol, nicotine, stimulants or benzodiazepines. The method is in [docs/methodology.md](docs/methodology.md).

Interactive dashboard: [Personality and Drug Use on Tableau Public](https://public.tableau.com/app/profile/michael.goldenitz/viz/PersonalityandDrugUse/Dashboard)

![Tableau dashboard](docs/images/Dashboard.png)

![Odds ratio heatmap](docs/images/odds_ratio_heatmap.png)

## Key findings

Sensation seeking is linked with last-year use of eight of the nine substances studied. Alcohol is the exception. A person one standard deviation higher on sensation seeking than another has 1.39 to 2.00 times the odds of having used the substance in the last year, after adjusting for the other traits, age, gender and a university degree flag. The alcohol result (1.46) does not stay significant after the Holm correction.

Openness to experience is strongest for hallucinogens and cannabis. The odds ratio is 1.97 for LSD, 1.85 for mushrooms and 2.27 for cannabis, against 1.05 for cocaine and 0.86 for alcohol. Openness also stays significant after the Holm correction for nicotine (1.30), benzodiazepines (1.35), amphetamines (1.31) and ecstasy (1.27), with smaller odds ratios.

Neuroticism is linked with one substance: benzodiazepines (odds ratio 1.57), which are prescription sedatives used for anxiety.

Impulsivity adds little once sensation seeking is in the model. The two scores correlate at r = 0.62, and amphetamines are the only substance where impulsivity's odds ratio is above 1.1 (1.28, not significant after correction). In other words, most of what impulsivity predicts is already carried by sensation seeking.

20 of the 63 trait effects (7 traits x 9 substances) stay significant after a Holm correction, which adjusts the p-values for the number of tests run.

## Data

The data is the [Drug Consumption (Quantified)](https://archive.ics.uci.edu/dataset/373/drug+consumption+quantified) file from the UCI Machine Learning Repository, DOI 10.24432/C5TC7S, licensed CC BY 4.0. Elaine Fehrman, Vincent Egan and Evgeny Mirkes collected it through an anonymous online survey. The file has 1,885 adult respondents (1,044 UK, 557 USA). It holds personality scores, demographic codes and use of 18 substances on a 7-level scale. The scripts decode these codes and write them to `data/processed/`.

The survey includes Semeron, a drug that does not exist, to catch over-claiming. 8 respondents said they had used it. They are excluded, which leaves 1,877.

## Method

Each substance has one logistic regression. The outcome is use in the last year. The predictors are the seven trait scores, age group, gender and a university degree flag (a university, master's or doctorate answer). Each model uses 1,877 respondents. The odds ratios are per 1 SD because the trait scores are standardized in the source file. The details, including the age bands, the variance inflation checks and the R replication, are in [docs/methodology.md](docs/methodology.md).

## Limitations

The sample is a convenience sample recruited online, mostly in the UK and USA. In it, 376 of 1,877 respondents (20.0%) used LSD in the last year. The results describe this sample. They do not estimate use in any wider population.

The data is cross-sectional. A trait linked with use does not show that the trait causes use.

Use is self-reported. The Semeron check catches only the most obvious over-claiming, so some reported use may be inflated.

"Used in the last year" mixes one-time use with heavy use. The models cannot separate traits linked with trying a drug from traits linked with using it often.

The demographic fields have no missing values, as `scripts/01_decode.py` checks. The "Other" country and "Other" ethnicity codes each group several answers into one category, so those groups cannot be broken down further.

## Dashboard and data flow

![Data flow](docs/images/diagram-dataflow.svg)

The flow runs from `data/raw/` to `data/processed/`, then to `results/` and `tableau/`, then to the dashboard in `dashboard/`.

## How to reproduce

1. Install Python 3.12 and R. The R script was run with R 4.3.3.
2. In the repo root, create a virtual environment and activate it. In Git Bash, run `python -m venv .venv` and then `source .venv/Scripts/activate`. In PowerShell, activate it with `.venv\Scripts\Activate.ps1`.
3. Install the pinned packages with `pip install -r requirements.txt`.
4. Run the analysis with `bash run_all.sh`. It runs the four scripts in order and rewrites the files in `data/processed/`, `results/`, `tableau/` and `docs/images/`.
5. Check the code with `ruff check .` and `pytest`.
6. Open `dashboard/personality-drug-use.twbx` in Tableau Desktop, or use the Tableau Public link above.

The raw file is already in `data/raw/drug_consumption.data`, so no download is needed. The analysis uses no random numbers, so it has no seed to set.

## Files

- `data/raw/drug_consumption.data`: the UCI file, unchanged
- `scripts/01_decode.py`: decodes the numeric codes and writes `data/processed/respondents.csv` and `use_long.csv`
- `scripts/02_analysis.py`: prevalence, trait profiles, collinearity check and the logistic regressions
- `scripts/03_models.R`: R replication of the regressions
- `scripts/04_charts.py`: the heatmap and the Tableau exports
- `results/`: `prevalence.csv`, `trait_profiles.csv`, `vif.csv`, `logit_odds_ratios.csv`, `r_logit_odds_ratios.csv`
- `tableau/`: `respondents.csv`, `use_long.csv` and `odds_ratios.csv` for the Tableau dashboard
- `dashboard/personality-drug-use.twbx`: the Tableau workbook, which embeds its own data extracts
- `docs/images/`: the figures used in this README, plus `github_card.png`, the GitHub social preview image
- `tests/`: pytest unit tests for the decoding and analysis rules
- `run_all.sh`: runs the four scripts in order

## Tools

Python 3.12 (pandas, numpy, statsmodels, matplotlib), R 4.3.3 with base packages only (`glm`, `confint.default`, `p.adjust`), Tableau, and pytest and ruff for checks.

## License

The code is MIT, see [LICENSE](LICENSE). Each data source keeps its own licence and terms. The UCI Drug Consumption (Quantified) file is licensed CC BY 4.0.

## Author

Michael Goldenitz. [LinkedIn](https://www.linkedin.com/in/michael-goldenitz/) · [GitHub](https://github.com/mgoldenitz)
