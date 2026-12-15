import logging

import streamlit as st

st.set_page_config(

    page_title="StudentIQ | Academic Intelligence",

    page_icon="🎓",

    layout="wide",

    initial_sidebar_state="expanded"
)

from services.config import (
    APP_VERSION,
    MODEL_VERSION
)

from services.session_service import (
    initialize_session
)

from services.prediction_service import (
    initialize_models
)

from services.database_service import (
    check_connection
)

from services.ui_components import (
    load_styles,
    render_footer
)

from views import (
    home,
    prediction,
    history,
    dashboard,
    about
)

logging.basicConfig(

    level=logging.INFO,

    format="%(levelname)s: %(message)s"
)

logger = logging.getLogger(__name__)


@st.cache_resource(show_spinner=False)
def initialize_prediction_engine():

    return initialize_models()


@st.cache_data(
    ttl=60,
    show_spinner=False
)
def database_available():

    return check_connection()


def render_sidebar():

    with st.sidebar:

        st.title("StudentIQ")

        st.caption(
            "Academic Intelligence Platform"
        )

        st.divider()

        page = st.radio(

            "Navigation",

            options=[

                "Home",

                "Prediction",

                "History",

                "Model Dashboard",

                "About"
            ],

            key="navigation"
        )

        st.divider()

        st.subheader("System status")

        st.success("ML engine ready")

        if database_available():

            st.success("MongoDB connected")

        else:

            st.warning(
                "MongoDB unavailable"
            )

            st.caption(
                "Prediction remains available."
            )

        st.divider()

        st.caption(
            f"Application: {APP_VERSION}"
        )

        st.caption(
            f"Model: {MODEL_VERSION}"
        )

        st.caption(
            "Educational research application"
        )

    return page


def main():

    initialize_session()

    load_styles()

    try:

        with st.spinner(
            "Initializing prediction engine..."
        ):

            initialize_prediction_engine()

    except Exception as error:

        logger.error(

            "Engine initialization failed: %s",

            type(error).__name__
        )

        st.error(

            "The prediction engine could not "
            "be initialized. Contact the "
            "application administrator."
        )

        st.stop()

    selected_page = render_sidebar()

    routes = {

        "Home": home.render,

        "Prediction": prediction.render,

        "History": history.render,

        "Model Dashboard": dashboard.render,

        "About": about.render
    }

    try:

        routes[selected_page]()

    except Exception as error:

        logger.error(

            "Page rendering failed: %s",

            type(error).__name__
        )

        st.error(

            "This page is temporarily unavailable. "
            "Please select another page or retry."
        )

    render_footer()


if __name__ == "__main__":

    main()
