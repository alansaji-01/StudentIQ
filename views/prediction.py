import logging

import streamlit as st

from services.ui_components import (
    render_student_fields,
    render_prediction_result
)

from services.prediction_service import (
    generate_prediction
)

from services.database_service import (
    save_prediction
)

from services.session_service import (
    get_session_id,
    set_latest_prediction,
    get_latest_prediction,
    clear_latest_prediction
)

logger = logging.getLogger(__name__)


def render():

    st.title("Student performance prediction")

    st.caption(
        "Enter student information to estimate "
        "the final examination grade."
    )

    mode = st.radio(

        "Prediction mode",

        options=["early", "later"],

        format_func=lambda value: (
            "Early prediction"
            if value == "early"
            else "Later prediction"
        ),

        horizontal=True,

        key="prediction_mode"
    )

    if mode == "early":

        st.info(
            "Early mode uses 9 input features "
            "without previous examination grades."
        )

    else:

        st.info(
            "Later mode uses 11 input features, "
            "including G1 and G2."
        )

    with st.form(
        key=f"prediction_form_{mode}"
    ):

        st.subheader("Student information")

        student_data = render_student_fields(mode)

        st.divider()

        consent = st.checkbox(

            "Save this prediction to my session history",

            value=False,

            key=f"save_consent_{mode}",

            help=(
                "Only the prediction result is saved. "
                "Raw student inputs are not stored. "
                "Saved results expire after 30 days."
            )
        )

        submitted = st.form_submit_button(

            "Generate prediction",

            type="primary",

            use_container_width=True
        )

    if submitted:

        clear_latest_prediction()

        try:

            with st.spinner(
                "Generating prediction..."
            ):

                result = generate_prediction(

                    student_data,

                    mode
                )

            set_latest_prediction(result)

            if consent:

                try:

                    save_prediction(

                        result,

                        get_session_id()
                    )

                    st.session_state[
                        "prediction_saved"
                    ] = True

                except Exception as error:

                    logger.warning(
                        "History save failed: %s",
                        type(error).__name__
                    )

                    st.session_state[
                        "storage_warning"
                    ] = (
                        "Prediction completed, but "
                        "history storage is unavailable."
                    )

        except (ValueError, TypeError):

            st.error(
                "Invalid student information. "
                "Check the entered values."
            )

        except Exception as error:

            logger.error(
                "Prediction failed: %s",
                type(error).__name__
            )

            st.error(
                "Prediction could not be completed. "
                "Please try again later."
            )

    result = get_latest_prediction()

    if result and result["mode"] == mode:

        st.divider()

        st.subheader("Prediction result")

        render_prediction_result(result)

        if st.session_state.get(
            "prediction_saved"
        ):

            st.success(
                "Prediction saved to your "
                "session history."
            )

        if st.session_state.get(
            "storage_warning"
        ):

            st.warning(
                st.session_state[
                    "storage_warning"
                ]
            )

        if st.button(
            "Clear prediction",
            key="clear_prediction"
        ):

            clear_latest_prediction()

            st.rerun()
