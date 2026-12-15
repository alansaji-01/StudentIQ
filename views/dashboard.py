import logging

import pandas as pd
import streamlit as st

from services.analytics_service import (
    load_model_performance
)

logger = logging.getLogger(__name__)


def render():

    st.title("Model performance dashboard")

    st.caption(
        "Evaluation results from the final "
        "reserved test dataset."
    )

    try:

        data = load_model_performance()

    except Exception as error:

        logger.warning(
            "Dashboard loading failed: %s",
            type(error).__name__
        )

        st.error(
            "Model evaluation data is unavailable."
        )

        return

    mode = st.radio(

        "Select prediction model",

        ["early", "later"],

        format_func=str.title,

        horizontal=True,

        key="dashboard_mode"
    )

    selected = data[data["Mode"] == mode]

    if selected.empty:

        st.error("Selected model is unavailable.")

        return

    model = selected.iloc[0]

    st.subheader(str(model["Model"]))

    st.caption(

        f'Configuration: {model["Configuration"]}'
    )

    first, second, third = st.columns(3)

    first.metric(

        "Test MAE",

        f'{model["Test_MAE"]:.3f}'
    )

    second.metric(

        "Test RMSE",

        f'{model["Test_RMSE"]:.3f}'
    )

    third.metric(

        "Test R²",

        f'{model["Test_R2"]:.3f}'
    )

    st.subheader("Academic risk classification")

    first, second, third = st.columns(3)

    first.metric(

        "Pass/fail accuracy",

        f'{model["Accuracy"] * 100:.2f}%'
    )

    second.metric(

        "Risk recall",

        f'{model["Risk_Recall"] * 100:.2f}%'
    )

    third.metric(

        "Risk F1 score",

        f'{model["Risk_F1"]:.3f}'
    )

    st.divider()

    st.subheader("Model comparison")

    comparison = data.set_index("Mode")[

        ["Test_MAE", "Test_RMSE"]
    ]

    st.bar_chart(comparison)

    st.caption(
        "Lower MAE and RMSE values indicate "
        "smaller prediction errors."
    )

    st.subheader("Explained variance")

    st.bar_chart(

        data.set_index("Mode")[["Test_R2"]]
    )

    st.caption(
        "R² can be negative. Higher values "
        "generally indicate better fit."
    )

    st.subheader("Risk classification comparison")

    risk_comparison = data.set_index("Mode")[

        [
            "Accuracy",
            "Balanced_Accuracy",
            "Risk_Precision",
            "Risk_Recall",
            "Risk_F1"
        ]
    ]

    st.bar_chart(risk_comparison)

    st.subheader("MAE confidence interval")

    st.write(

        f'95% bootstrap confidence interval: '
        f'{model["MAE_CI_Lower"]:.3f} to '
        f'{model["MAE_CI_Upper"]:.3f} marks.'
    )

    st.caption(

        f'Final test records: '
        f'{int(model["Test_Records"])}'
    )

    st.subheader("Complete evaluation report")

    st.dataframe(

        data.round(4),

        use_container_width=True,

        hide_index=True
    )

    st.download_button(

        "Download model evaluation report",

        data=data.to_csv(
            index=False
        ).encode("utf-8"),

        file_name="studentiq_model_performance.csv",

        mime="text/csv",

        use_container_width=True
    )

    with st.expander("Understanding evaluation metrics"):

        st.markdown(
            """
            **MAE:** Average absolute grade error.

            **RMSE:** Error metric that penalizes
            larger prediction errors.

            **R²:** Proportion of target variance
            explained relative to a mean baseline.

            **Accuracy:** Correct pass/fail
            classifications divided by all predictions.

            **Risk recall:** Proportion of actual
            at-risk students correctly identified.

            **Risk precision:** Proportion of predicted
            at-risk students who were actually at risk.

            **F1:** Harmonic mean of precision and recall.
            """
        )

    st.warning(
        "These results describe a small Portuguese "
        "secondary-school dataset. They do not "
        "establish performance on Indian college students."
    )
