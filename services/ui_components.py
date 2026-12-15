
import streamlit as st

from .config import (
    ASSETS_ROOT,
    STUDY_TIME_OPTIONS,
    TRAVEL_TIME_OPTIONS
)

from .prediction_service import get_risk_message


def load_styles():

    css = (
        ASSETS_ROOT / "styles.css"
    ).read_text(encoding="utf-8")

    st.markdown(

        "<style>" + css + "</style>",

        unsafe_allow_html=True
    )


def render_hero():

    st.markdown(

        """
        <div class="studentiq-hero">
            <h1>StudentIQ</h1>
            <p>
                Intelligent academic performance
                prediction and student risk analytics.
            </p>
        </div>
        """,

        unsafe_allow_html=True
    )


def render_prediction_result(result):

    grade = result["predicted_grade"]

    first, second, third = st.columns(3)

    first.metric(

        "Predicted grade",

        f"{grade:.2f}/20"
    )

    second.metric(

        "Estimated percentage",

        f'{result["predicted_percentage"]:.2f}%'
    )

    third.metric(

        "Academic status",

        result["academic_status"]
    )

    st.progress(

        min(1.0, max(0.0, grade / 20))
    )

    if result["at_risk"]:

        st.warning(get_risk_message(result))

    else:

        st.success(get_risk_message(result))

    st.caption(

        f'Model: {result["model"]} | '
        f'Version: {result["model_version"]}'
    )

    st.caption(

        "Risk classification uses the unrounded "
        "prediction and a passing threshold of 10/20."
    )

    st.info(

        "This prediction is an educational estimate, "
        "not an official academic result."
    )


def render_student_fields(mode):

    left, right = st.columns(2)

    with left:

        studytime = st.selectbox(

            "Weekly study time",

            options=[1, 2, 3, 4],

            index=2,

            format_func=STUDY_TIME_OPTIONS.get,

            key=f"{mode}_studytime"
        )

        failures = st.selectbox(

            "Previous failure category",

            options=[0, 1, 2, 3],

            key=f"{mode}_failures"
        )

        schoolsup = st.radio(

            "Extra school educational support",

            ["no", "yes"],

            horizontal=True,

            key=f"{mode}_schoolsup"
        )

        paid = st.radio(

            "Paid extra classes",

            ["no", "yes"],

            horizontal=True,

            key=f"{mode}_paid"
        )

    with right:

        traveltime = st.selectbox(

            "Travel time to school",

            options=[1, 2, 3, 4],

            format_func=TRAVEL_TIME_OPTIONS.get,

            key=f"{mode}_traveltime"
        )

        famsup = st.radio(

            "Family educational support",

            ["yes", "no"],

            horizontal=True,

            key=f"{mode}_famsup"
        )

        activities = st.radio(

            "Extracurricular activities",

            ["yes", "no"],

            horizontal=True,

            key=f"{mode}_activities"
        )

        higher = st.radio(

            "Intention to pursue higher education",

            ["yes", "no"],

            horizontal=True,

            key=f"{mode}_higher"
        )

    internet = st.radio(

        "Internet access at home",

        ["yes", "no"],

        horizontal=True,

        key=f"{mode}_internet"
    )

    data = {

        "studytime": studytime,

        "traveltime": traveltime,

        "failures": failures,

        "schoolsup": schoolsup,

        "famsup": famsup,

        "paid": paid,

        "activities": activities,

        "higher": higher,

        "internet": internet
    }

    if mode == "later":

        st.subheader("Previous examination grades")

        left, right = st.columns(2)

        with left:

            data["G1"] = st.number_input(

                "First period grade (G1)",

                min_value=0,

                max_value=20,

                value=14,

                step=1,

                key="later_G1"
            )

        with right:

            data["G2"] = st.number_input(

                "Second period grade (G2)",

                min_value=0,

                max_value=20,

                value=16,

                step=1,

                key="later_G2"
            )

    return data


def render_footer():

    st.markdown(

        """
        <div class="studentiq-footer">
            StudentIQ v1.0.0 |
            Educational Machine Learning Project
        </div>
        """,

        unsafe_allow_html=True
    )
