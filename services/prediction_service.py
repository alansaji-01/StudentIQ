
import sys

from .config import ENGINE_ROOT

engine_directory = str(ENGINE_ROOT)

if engine_directory not in sys.path:

    sys.path.insert(0, engine_directory)

from studentiq.prediction import (
    predict_grade,
    load_model,
    load_configuration
)

from studentiq.integrity import verify_integrity


def initialize_models():

    verify_integrity()

    load_model("early")

    load_model("later")

    return True


def generate_prediction(data, mode):

    if mode not in ("early", "later"):

        raise ValueError("Invalid prediction mode.")

    return predict_grade(
        data,
        mode=mode
    )


def get_model_information():

    return load_configuration()["models"]


def get_risk_message(result):

    if result["at_risk"]:

        return (
            "The estimated grade is below the "
            "passing threshold. Additional academic "
            "support may be beneficial."
        )

    return (
        "The estimated grade meets the passing "
        "threshold. This does not guarantee an "
        "actual examination result."
    )
