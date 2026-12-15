# StudentIQ - Early Prediction Model

## Model Information

- Model version: v1
- Algorithm: Ridge Regression
- Configuration: Early Baseline
- Training records: 316
- Final test records: 79
- Cross-validation folds: 5
- Target variable: G3
- Prediction range: 0-20

## Raw Input Features

studytime, traveltime, failures, schoolsup, famsup, paid, activities, higher, internet

## Pipeline Features

studytime, traveltime, failures, schoolsup, famsup, paid, activities, higher, internet

## Hyperparameters

{
    "model__fit_intercept": true,
    "model__alpha": 17.78279410038923
}

## Final Model Performance

- Cross-validation MAE: 3.1997
- Test MAE: 3.7269
- Test RMSE: 4.5723
- Test R2: -0.0196
- Pass/fail accuracy: 65.82%
- At-risk recall: 40.74%
- Risk F1 score: 0.4490
- MAE confidence interval:
  3.1729 -
  4.3349

## Dataset

UCI Student Performance Dataset.

Mathematics course containing 395 records from
Portuguese secondary schools.

Source:
https://archive.ics.uci.edu/dataset/320/student+performance

## Intended Usage

Academic performance estimation, educational research
and demonstration of machine learning techniques.

## Limitations

- Small and population-specific dataset.
- Not validated for Indian college or MCA students.
- Predictions are estimates rather than official grades.
- Fairness across demographic groups is not established.
- Earlier full-dataset exploratory analysis limits
  strict holdout independence.
- Cross-validation model selection may introduce optimism.
- Feature importance does not establish causation.

## Responsible Usage

Do not use predictions as the sole basis for admissions,
scholarships, disciplinary decisions or academic exclusion.

## Environment

Python: 3.13.18
Scikit-learn: 1.6.1

The locked model was serialized without retraining.
