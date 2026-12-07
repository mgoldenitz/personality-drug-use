# Methodology

This file holds the detail behind the README. The data, the models and the checks are described here in full.

## Data

The UCI file has one row per respondent and 32 columns, with no header. `scripts/01_decode.py` gives the columns names and converts the numeric codes back to labels. Age, gender, education, country and ethnicity are decoded. The file stores these codes with 5 decimals, so the script rounds each code to 5 decimals before it matches the label.

The personality scores come from three instruments. The NEO-FFI-R measures neuroticism, extraversion, openness, agreeableness and conscientiousness. The BIS-11 (Barratt Impulsiveness Scale) measures impulsivity. The ImpSS (Impulsive Sensation Seeking scale) measures sensation seeking. The scores come already standardized, so odds ratios are per 1 SD.

Substance use is coded CL0 (never used) to CL6 (used in the last day). CL1 is used over a decade ago, CL2 is used in the last decade, CL3 is used in the last year, CL4 is used in the last month, and CL5 is used in the last week. The script writes the level as a number from 0 to 6.

A respondent counts as holding a university degree if the education answer is "University degree", "Master's degree" or "Doctorate".

## Analysis set

The Semeron check marks 8 respondents who said they had used a drug that does not exist. The analysis set excludes them, which leaves 1,877 respondents. All counts below use this set.

## Outcome and predictors

The outcome is last-year use: level CL3 or higher is coded 1, and level CL0 to CL2 is coded 0. The analysis covers nine substances: alcohol, nicotine, cannabis, benzodiazepines, amphetamines, cocaine, ecstasy, mushrooms and LSD. The file has nine more substances that are not analysed: amyl nitrite, caffeine, chocolate, crack, heroin, ketamine, legal highs, methamphetamine and volatile substance abuse. The file also has Semeron, the check drug.

The predictors are the seven trait scores, age group, gender and the degree flag.

## Age bands

The file has six age groups. The 45-54, 55-64 and 65+ groups are combined into one 45+ band. The 55-64 and 65+ groups hold 111 people, and they had too few last-year users of some substances. With those groups kept apart, some models did not converge. The final bands are 18-24, 25-34, 35-44 and 45+.

## Models

Each substance has one logistic regression. The model includes all seven traits, the age band, gender and the degree flag. The script fits each model with `statsmodels` and stops if a model does not converge. Each model uses 1,877 respondents.

The reported values are odds ratios, which are the exponential of each coefficient, with 95% confidence intervals and p-values. The p-values are adjusted for the 63 trait effects with the Holm method, which is reported as `p_holm`.

The R script in `scripts/03_models.R` refits the same nine models with `glm()`. Its odds ratios match the Python ones to three decimals for all 63 effects. The R script uses base R only.

## Checks

Variance inflation factors measure how much the traits overlap with one another. All seven traits have a value under 2. The largest is 1.91, for sensation seeking. The smallest is 1.15, for agreeableness. The correlation between impulsivity and sensation seeking is r = 0.62.

The analysis uses no random numbers. Its results do not depend on a seed.

## Descriptives

The prevalence file gives last-year counts and never-used counts for each substance, out of 1,877 respondents. Last-year counts range from 376 for LSD to 1,742 for alcohol.

For each substance and trait, the trait profile file gives the mean score for last-year users and for never users, the group sizes and Cohen's d. Cohen's d is the difference in means divided by the pooled standard deviation of the two groups.

## Substance groups

The groups in the results are as follows. Legal covers alcohol and nicotine. Cannabis covers cannabis. Depressant covers benzodiazepines. Stimulant covers amphetamines, cocaine and ecstasy. Hallucinogen covers mushrooms and LSD.

## Overlapping counts

The counts for each substance overlap. A respondent who used several substances appears in the count for each of them. The counts for the groups overlap in the same way. Do not add the counts across substances or groups, because the total would count some respondents more than once.

The 63 trait effects come from the same 1,877 respondents, so they are not independent tests.

## Figures and dashboard files

`scripts/04_charts.py` draws the heatmap in `docs/images/odds_ratio_heatmap.png`. The asterisk marks a Holm-adjusted p-value below 0.05. The same script writes the three CSV files in `tableau/`. The Tableau workbook in `dashboard/` was built from those files and embeds its own data extracts.
