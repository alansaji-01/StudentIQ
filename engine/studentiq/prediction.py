
import json
import math
import platform

from pathlib import Path
from functools import lru_cache

import joblib
import pandas as pd
import sklearn

from .validation import validate_input
from .integrity import verify_integrity
from .feature_engineering import engineer_features

PACKAGE_ROOT = Path(__file__).resolve().parents[1]


@lru_cache(maxsize=1)
def load_configuration():

    verify_integrity()

    config_path = (
        PACKAGE_ROOT
        / "artifacts"
        / "model_config.json"
    )

    with open(config_path, encoding="utf-8") as file:
        return json.load(file)


@lru_cache(maxsize=2)
def load_model(mode):

    config = load_configuration()

    if mode not in config["models"]:
        raise ValueError("Invalid prediction mode.")

    if sklearn.__version__ != config["sklearn_version"]:
        raise RuntimeError(
            "Incompatible scikit-learn version."
        )

    if platform.python_version_tuple()[:2] != tuple(
        config["python_version"].split(".")[:2]
    ):
        raise RuntimeError(
            "Incompatible Python version."
        )

    model_path = (
        PACKAGE_ROOT
        / config["models"][mode]["artifact"]
    )

    return joblib.load(model_path)


def prepare_features(data, mode):

    validated = validate_input(data, mode)

    config = load_configuration()

    model_config = config["models"][mode]

    frame = pd.DataFrame(
        [validated],
        columns=model_config["raw_features"]
    )

    if model_config["requires_feature_engineering"]:

        frame = engineer_features(
            frame.copy(),
            mode=mode
        )

    expected_features = model_config["pipeline_features"]

    missing = set(expected_features) - set(frame.columns)

    if missing:
        raise RuntimeError(
            f"Missing features: {sorted(missing)}"
        )

    return frame.loc[:, expected_features]


def predict_grade(data, mode="early"):

    features = prepare_features(data, mode)

    config = load_configuration()

    model = load_model(mode)

    raw_prediction = float(
        model.predict(features)[0]
    )

    if not math.isfinite(raw_prediction):
        raise RuntimeError(
            "Invalid model prediction."
        )

    grade = max(
        config["prediction_min"],
        min(
            config["prediction_max"],
            raw_prediction
        )
    )

    at_risk = grade < config["pass_threshold"]

    return {

        "mode": mode,

        "predicted_grade": grade,

        "maximum_grade": config["prediction_max"],

        "predicted_percentage": round(
            grade / config["prediction_max"] * 100,
            2
        ),

        "academic_status":
            "At Risk" if at_risk else "Predicted Pass",

        "at_risk": bool(at_risk),

        "model": config["models"][mode]["algorithm"],

        "model_version": config["model_version"]
    }
