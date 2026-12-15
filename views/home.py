import streamlit as st

from services.ui_components import render_hero

from services.session_service import navigate


def start_prediction(mode):

    st.session_state["prediction_mode"] = mode

    navigate("Prediction")


def render():

    render_hero()

    st.write(
        "Estimate academic performance using "
        "machine learning and identify potential "
        "academic risk."
    )

    first, second, third, fourth = st.columns(4)

    first.metric("Dataset records", 395)

    second.metric("Final models", 2)

    third.metric("Training records", 316)

    fourth.metric("Test records", 79)

    st.divider()

    st.subheader("Choose a prediction mode")

    left, right = st.columns(2)

    with left:

        with st.container(border=True):

            st.subheader("Early prediction")

            st.write(
                "Estimate final academic grades "
                "without previous examination marks."
            )

            st.caption("9 input features")

            st.write(
                "Suitable for demonstrating early "
                "academic risk identification."
            )

            st.button(
                "Start early prediction",
                key="home_early",
                use_container_width=True,
                on_click=start_prediction,
                args=("early",)
            )

    with right:

        with st.container(border=True):

            st.subheader("Later prediction")

            st.write(
                "Estimate final grades using "
                "previous examination results "
                "and academic indicators."
            )

            st.caption("11 input features")

            st.write(
                "Includes first and second "
                "period examination grades."
            )

            st.button(
                "Start later prediction",
                key="home_later",
                use_container_width=True,
                on_click=start_prediction,
                args=("later",)
            )

    st.divider()

    st.subheader("Application capabilities")

    st.markdown(
        """
        - Machine learning-based grade prediction
        - Automatic input validation
        - Academic risk indicators
        - Optional MongoDB prediction history
        - Actual model evaluation metrics
        - CSV history exports
        """
    )

    st.info(
        "StudentIQ is an educational research "
        "application. Its predictions should not "
        "replace professional academic assessment."
    )
