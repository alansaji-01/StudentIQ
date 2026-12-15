
import pandas as pd

from .config import DATA_ROOT


def load_model_performance():

    path = DATA_ROOT / "model_performance.csv"

    data = pd.read_csv(path)

    required = {

        "Mode",

        "Model",

        "Test_MAE",

        "Test_RMSE",

        "Test_R2",

        "Accuracy",

        "Risk_Recall"
    }

    missing = required - set(data.columns)

    if missing:

        raise ValueError(
            "Incomplete model performance data."
        )

    return data


def get_mode_performance(mode):

    data = load_model_performance()

    selected = data[data["Mode"] == mode]

    if selected.empty:

        raise ValueError(
            "Model performance unavailable."
        )

    return selected.iloc[0].to_dict()


def history_to_dataframe(history):

    data = pd.DataFrame(history)

    if data.empty:

        return data

    if "created_at" in data.columns:

        data["created_at"] = pd.to_datetime(

            data["created_at"],

            utc=True
        )

    return data


def export_history_csv(history):

    data = history_to_dataframe(history)

    return data.to_csv(
        index=False
    ).encode("utf-8")
