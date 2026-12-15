import uuid

import streamlit as st


def initialize_session():

    defaults = {

        "session_id": str(uuid.uuid4()),

        "latest_prediction": None,

        "prediction_saved": False,

        "storage_warning": None,

        "prediction_mode": "early",

        "navigation": "Home",

        "history_deleted": False
    }

    for key, value in defaults.items():

        if key not in st.session_state:

            st.session_state[key] = value


def get_session_id():

    return st.session_state["session_id"]


def set_latest_prediction(result):

    st.session_state["latest_prediction"] = result

    st.session_state["prediction_saved"] = False

    st.session_state["storage_warning"] = None


def get_latest_prediction():

    return st.session_state.get(
        "latest_prediction"
    )


def clear_latest_prediction():

    st.session_state["latest_prediction"] = None

    st.session_state["prediction_saved"] = False

    st.session_state["storage_warning"] = None


def navigate(page):

    st.session_state["navigation"] = page
