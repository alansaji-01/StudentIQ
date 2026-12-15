# StudentIQ - Later Prediction Model

## Model Information

- Model version: v1
- Algorithm: Lasso Regression
- Configuration: Later Engineered
- Training records: 316
- Final test records: 79
- Cross-validation folds: 5
- Target variable: G3
- Prediction range: 0-20

## Raw Input Features

studytime, traveltime, failures, schoolsup, famsup, paid, activities, higher, internet, G1, G2

## Pipeline Features

studytime, traveltime, failures, schoolsup, famsup, paid, activities, higher, internet, G1, G2, study_travel_balance, support_count, has_previous_failure, previous_grade_average, grade_improvement, grade_consistency

## Hyperparameters

{
    "model__max_iter": 20000,
    "model__fit_intercept": true,
    "model__alpha": 0.21544346900318845
}

## Final Model Performance

- Cross-validation MAE: 1.0911
- Test MAE: 1.1601
- Test RMSE: 2.0670
- Test R2: 0.7916
- Pass/fail accuracy: 86.08%
- At-risk recall: 100.00%
- Risk F1 score: 0.8308
- MAE confidence interval:
  0.8323 -
  1.5847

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
