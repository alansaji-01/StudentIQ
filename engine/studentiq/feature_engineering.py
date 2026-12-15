# DEPLOYMENT FEATURE CONSTANTS
early_features = ['studytime', 'traveltime', 'failures', 'schoolsup', 'famsup', 'paid', 'activities', 'higher', 'internet']

later_features = ['studytime', 'traveltime', 'failures', 'schoolsup', 'famsup', 'paid', 'activities', 'higher', 'internet', 'G1', 'G2']

import numpy as np
import pandas as pd

def engineer_features(X, mode="early"):

    if mode not in ["early", "later"]:
        raise ValueError("Invalid prediction mode")

    required = (
        early_features if mode == "early"
        else later_features
    )

    missing = [
        column for column in required
        if column not in X.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required features: {missing}"
        )

    data = X[required].copy()

    # Study and travel category balance
    data["study_travel_balance"] = (
        data["studytime"] - data["traveltime"]
    )

    # Educational support count
    support_columns = [
        "schoolsup",
        "famsup",
        "paid"
    ]

    support_values = data[support_columns].apply(
        lambda col: col.map({"yes": 1, "no": 0})
    )

    data["support_count"] = support_values.sum(
        axis=1,
        min_count=3
    )

    # Previous failure indicator
    data["has_previous_failure"] = np.where(
        data["failures"].isna(),
        np.nan,
        (data["failures"] > 0).astype(int)
    )

    # Later prediction features
    if mode == "later":

        data["previous_grade_average"] = (
            data["G1"] + data["G2"]
        ) / 2

        data["grade_improvement"] = (
            data["G2"] - data["G1"]
        )

        data["grade_consistency"] = (
            data["G2"] - data["G1"]
        ).abs()

    return data

