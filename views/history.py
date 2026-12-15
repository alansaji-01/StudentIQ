import logging

import streamlit as st

from services.database_service import (
    get_prediction_history,
    delete_prediction_history
)

from services.analytics_service import (
    history_to_dataframe,
    export_history_csv
)

from services.session_service import (
    get_session_id
)

logger = logging.getLogger(__name__)


def render():

    st.title("Prediction history")

    st.caption(
        "View predictions saved during "
        "your current application session."
    )

    st.info(
        "Saved predictions expire after 30 days. "
        "History is session-specific and may not "
        "be accessible after the session ends."
    )

    if st.session_state.get("history_deleted"):

        st.success("Your saved history was deleted.")

        st.session_state["history_deleted"] = False

    try:

        history = get_prediction_history(

            get_session_id()
        )

    except Exception as error:

        logger.warning(
            "History retrieval failed: %s",
            type(error).__name__
        )

        st.warning(
            "Prediction history is temporarily "
            "unavailable. You can still generate "
            "new predictions."
        )

        return

    if not history:

        st.info(
            "No saved predictions in this session."
        )

        return

    data = history_to_dataframe(history)

    first, second, third = st.columns(3)

    first.metric(

        "Displayed predictions",

        len(data)
    )

    second.metric(

        "Average predicted grade",

        f'{data["predicted_grade"].mean():.2f}/20'
    )

    third.metric(

        "At-risk predictions",

        int(data["at_risk"].sum())
    )

    st.caption(
        "Showing up to 100 recent predictions."
    )

    st.divider()

    selected_mode = st.selectbox(

        "Filter prediction mode",

        ["All", "Early", "Later"]
    )

    filtered = data.copy()

    if selected_mode != "All":

        filtered = filtered[

            filtered["mode"] ==
            selected_mode.lower()
        ]

    display_columns = [

        "created_at",

        "mode",

        "predicted_grade",

        "predicted_percentage",

        "academic_status",

        "model",

        "model_version"
    ]

    st.dataframe(

        filtered[display_columns],

        use_container_width=True,

        hide_index=True,

        column_config={

            "created_at": st.column_config.DatetimeColumn(
                "Created at (UTC)"
            ),

            "mode": "Prediction mode",

            "predicted_grade":
                st.column_config.NumberColumn(
                    "Grade /20",
                    format="%.2f"
                ),

            "predicted_percentage":
                st.column_config.NumberColumn(
                    "Percentage",
                    format="%.2f%%"
                ),

            "academic_status": "Academic status",

            "model": "Algorithm",

            "model_version": "Version"
        }
    )

    st.download_button(

        label="Download history CSV",

        data=export_history_csv(

            filtered[display_columns]
            .to_dict("records")
        ),

        file_name="studentiq_prediction_history.csv",

        mime="text/csv",

        use_container_width=True
    )

    st.divider()

    with st.expander("Delete saved prediction history"):

        confirmed = st.checkbox(

            "I understand that this deletes all "
            "saved predictions for my current session.",

            key="confirm_history_delete"
        )

        if st.button(

            "Delete my saved history",

            disabled=not confirmed,

            key="delete_history"
        ):

            try:

                delete_prediction_history(

                    get_session_id()
                )

                st.session_state[
                    "history_deleted"
                ] = True

                st.session_state[
                    "prediction_saved"
                ] = False

                st.rerun()

            except Exception as error:

                logger.warning(
                    "History deletion failed: %s",
                    type(error).__name__
                )

                st.error(
                    "History could not be deleted. "
                    "Please try again."
                )
