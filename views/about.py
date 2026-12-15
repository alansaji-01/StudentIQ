import streamlit as st

from services.config import (
    ENGINE_ROOT,
    APP_VERSION,
    MODEL_VERSION
)


def render():

    st.title("About StudentIQ")

    st.write(
        "StudentIQ is a machine learning-based "
        "academic performance prediction system "
        "developed as an educational software project."
    )

    first, second = st.columns(2)

    first.metric(
        "Application version",
        APP_VERSION
    )

    second.metric(
        "Model version",
        MODEL_VERSION
    )

    st.divider()

    st.subheader("Project objectives")

    st.markdown(
        """
        - Estimate final student examination grades.
        - Demonstrate early academic risk prediction.
        - Compare early and later prediction models.
        - Provide interpretable evaluation metrics.
        - Integrate machine learning with MongoDB.
        - Deliver a reusable prediction application.
        """
    )

    st.subheader("Dataset information")

    st.write(
        "UCI Student Performance Dataset, "
        "Mathematics course."
    )

    st.write(
        "The dataset contains 395 student records "
        "from Portuguese secondary schools."
    )

    st.markdown(
        "[Original UCI dataset]"
        "(https://archive.ics.uci.edu/"
        "dataset/320/student+performance)"
    )

    st.subheader("Technology stack")

    st.markdown(
        """
        | Technology | Purpose |
        |---|---|
        | Python | Application development |
        | Streamlit | Web interface |
        | Scikit-learn | Machine learning |
        | Pandas | Data processing |
        | NumPy | Numerical computation |
        | MongoDB Atlas | Prediction storage |
        | Joblib | Model serialization |
        | SHA-256 | Artifact integrity checks |
        """
    )

    st.subheader("Machine learning methodology")

    st.markdown(
        """
        Dataset collection → Data preprocessing →
        Feature engineering → Model training →
        Cross-validation → Hyperparameter tuning →
        Final evaluation → Serialization →
        Application integration
        """
    )

    st.subheader("Model documentation")

    for mode in ["early", "later"]:

        card_path = (

            ENGINE_ROOT

            / "docs"

            / f"{mode}_model_card.md"
        )

        if card_path.is_file():

            with st.expander(
                f"{mode.title()} model card"
            ):

                st.markdown(

                    card_path.read_text(
                        encoding="utf-8"
                    )
                )

    st.subheader("Privacy policy")

    st.markdown(
        """
        StudentIQ does not request student names,
        email addresses or telephone numbers.

        Raw prediction inputs are processed in
        memory and are not stored in MongoDB.

        Prediction results are saved only when
        the user explicitly enables storage.

        Saved history is associated with a random
        session identifier and expires after 30 days.

        Users may delete the saved history for
        their active session.

        This application does not provide
        authenticated personal accounts.
        """
    )

    st.subheader("Limitations")

    st.warning(
        "The models have not been validated for "
        "Indian schools, colleges or MCA students. "
        "Predictions must not be used as the sole "
        "basis for academic decisions."
    )
