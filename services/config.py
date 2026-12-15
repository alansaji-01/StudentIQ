
import os

from pathlib import Path

APP_ROOT = Path(__file__).resolve().parents[1]

ENGINE_ROOT = APP_ROOT / "engine"

DATA_ROOT = APP_ROOT / "data"

ASSETS_ROOT = APP_ROOT / "assets"

APP_NAME = "StudentIQ"

APP_VERSION = "1.0.0"

MODEL_VERSION = "v1"

DATABASE_NAME = "studentiq"

PREDICTIONS_COLLECTION = "predictions"

PASS_THRESHOLD = 10

MAXIMUM_GRADE = 20

HISTORY_LIMIT = 100

HISTORY_RETENTION_DAYS = 30

STUDY_TIME_OPTIONS = {

    1: "Less than 2 hours",

    2: "2-5 hours",

    3: "5-10 hours",

    4: "More than 10 hours"
}

TRAVEL_TIME_OPTIONS = {

    1: "Less than 15 minutes",

    2: "15-30 minutes",

    3: "30-60 minutes",

    4: "More than 60 minutes"
}


def get_mongodb_uri():

    uri = os.environ.get("MONGODB_URI")

    if uri:

        return uri

    try:

        import streamlit as st

        return st.secrets.get("MONGODB_URI")

    except Exception:

        return None
