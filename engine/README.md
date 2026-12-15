# StudentIQ ML Engine

Version: 1.0.0

## Overview

StudentIQ estimates student final examination grades
using trained machine learning regression models.

## Features

- Early academic performance prediction
- Later academic performance prediction
- Input validation
- Automatic feature engineering
- Academic risk identification
- Serialized machine learning pipelines
- SHA-256 artifact verification

## Installation

Run from the package root:

    python -m pip install -r requirements.txt

## Example

    from studentiq.prediction import predict_grade

    student = {
        "studytime": 3,
        "traveltime": 1,
        "failures": 0,
        "schoolsup": "no",
        "famsup": "yes",
        "paid": "no",
        "activities": "yes",
        "higher": "yes",
        "internet": "yes"
    }

    result = predict_grade(student, mode="early")

    print(result)

## Prediction Modes

Early mode requires 9 input features.

Later mode requires the same features plus G1 and G2.

## Testing

    python -m unittest discover -s tests -v

## Security

Only load trusted serialized model artifacts.

Do not expose MongoDB credentials or API keys.

## Limitations

The models were trained using Portuguese secondary
school data and have not been validated for Indian
college students.

Predictions are educational estimates, not official
academic results.

See docs/ for detailed model cards.
