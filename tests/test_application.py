from pathlib import Path
import unittest
import uuid
import csv
import io

from unittest.mock import patch

from streamlit.testing.v1 import AppTest

from services.analytics_service import (
    export_history_csv,
    load_model_performance
)

from services.database_service import (
    validate_session_id
)

from services.prediction_service import (
    generate_prediction
)


class StudentIQApplicationTests(unittest.TestCase):

    def setUp(self):

        self.database_patch = patch(
            "services.database_service.get_mongodb_uri",
            return_value=None
        )

        self.database_patch.start()

        self.addCleanup(
            self.database_patch.stop
        )

        self.app = AppTest.from_file(
            str(Path(__file__).resolve().parents[1] / "app.py"),
            default_timeout=60
        ).run()

        self.sample = {

            "studytime": 3,
            "traveltime": 1,
            "failures": 0,
            "schoolsup": "no",
            "famsup": "yes",
            "paid": "no",
            "activities": "yes",
            "higher": "yes",
            "internet": "yes"
        }

    def navigate(self, page):

        self.app.radio(
            key="navigation"
        ).set_value(page).run()

    def open_prediction(self, mode="early"):

        self.navigate("Prediction")

        self.app.radio(
            key="prediction_mode"
        ).set_value(mode).run()

    def submit_prediction(self):

        button = next(

            button

            for button in self.app.button

            if button.label == "Generate prediction"
        )

        button.click().run()

    def test_application_startup(self):

        self.assertEqual(
            len(self.app.exception), 0
        )

        self.assertEqual(
            len(self.app.error), 0
        )

    def test_all_pages(self):

        for page in [

            "Home",
            "Prediction",
            "History",
            "Model Dashboard",
            "About"
        ]:

            self.navigate(page)

            self.assertEqual(
                len(self.app.exception), 0
            )

            self.assertEqual(
                len(self.app.error), 0
            )

    def test_early_prediction(self):

        self.open_prediction("early")

        self.submit_prediction()

        result = self.app.session_state[
            "latest_prediction"
        ]

        self.assertEqual(
            result["mode"], "early"
        )

        self.assertTrue(
            0 <= result["predicted_grade"] <= 20
        )

    def test_later_prediction(self):

        self.open_prediction("later")

        self.app.number_input(
            key="later_G1"
        ).set_value(14)

        self.app.number_input(
            key="later_G2"
        ).set_value(16)

        self.submit_prediction()

        result = self.app.session_state[
            "latest_prediction"
        ]

        self.assertEqual(
            result["mode"], "later"
        )

        self.assertTrue(
            0 <= result["predicted_grade"] <= 20
        )

    def test_default_consent_disabled(self):

        self.open_prediction("early")

        self.assertFalse(

            self.app.checkbox(
                key="save_consent_early"
            ).value
        )

    def test_no_storage_without_consent(self):

        self.open_prediction("early")

        with patch(
            "views.prediction.save_prediction"
        ) as mocked_save:

            self.submit_prediction()

            mocked_save.assert_not_called()

    def test_storage_with_consent(self):

        self.open_prediction("early")

        self.app.checkbox(
            key="save_consent_early"
        ).set_value(True)

        with patch(

            "views.prediction.save_prediction",

            return_value=str(uuid.uuid4())

        ) as mocked_save:

            self.submit_prediction()

            mocked_save.assert_called_once()

            result, session_id = (
                mocked_save.call_args.args
            )

            self.assertEqual(

                session_id,

                self.app.session_state[
                    "session_id"
                ]
            )

            self.assertNotIn(
                "studytime", result
            )

            self.assertNotIn(
                "G1", result
            )

            self.assertTrue(

                self.app.session_state[
                    "prediction_saved"
                ]
            )

    def test_database_failure_fallback(self):

        self.open_prediction("early")

        self.app.checkbox(
            key="save_consent_early"
        ).set_value(True)

        with patch(

            "views.prediction.save_prediction",

            side_effect=RuntimeError(
                "Simulated database outage"
            )
        ):

            self.submit_prediction()

        self.assertIsNotNone(

            self.app.session_state[
                "latest_prediction"
            ]
        )

        self.assertFalse(

            self.app.session_state[
                "prediction_saved"
            ]
        )

        self.assertIsNotNone(

            self.app.session_state[
                "storage_warning"
            ]
        )

    def test_prediction_failure_handling(self):

        self.open_prediction("early")

        with patch(

            "views.prediction.generate_prediction",

            side_effect=RuntimeError(
                "Simulated model failure"
            )
        ):

            self.submit_prediction()

        self.assertEqual(
            len(self.app.exception), 0
        )

        self.assertIsNone(

            self.app.session_state[
                "latest_prediction"
            ]
        )

        self.assertTrue(

            any(

                "Prediction could not be completed"
                in error.value

                for error in self.app.error
            )
        )

    def test_invalid_input_handling(self):

        self.open_prediction("early")

        with patch(

            "views.prediction.generate_prediction",

            side_effect=ValueError(
                "Simulated invalid input"
            )
        ):

            self.submit_prediction()

        self.assertEqual(
            len(self.app.exception), 0
        )

        self.assertTrue(

            any(

                "Invalid student information"
                in error.value

                for error in self.app.error
            )
        )

    def test_invalid_session_id(self):

        with self.assertRaises(ValueError):

            validate_session_id("invalid-id")

    def test_unique_session_ids(self):

        another = AppTest.from_file(

            str(Path(__file__).resolve().parents[1] / "app.py"),

            default_timeout=60

        ).run()

        self.assertNotEqual(

            self.app.session_state[
                "session_id"
            ],

            another.session_state[
                "session_id"
            ]
        )

    def test_csv_export(self):

        history = [

            {

                "mode": "early",

                "predicted_grade": 14.5,

                "academic_status": "Predicted Pass"
            }
        ]

        exported = export_history_csv(
            history
        ).decode("utf-8")

        rows = list(

            csv.DictReader(
                io.StringIO(exported)
            )
        )

        self.assertEqual(len(rows), 1)

        self.assertEqual(
            rows[0]["mode"], "early"
        )

        self.assertEqual(
            float(rows[0]["predicted_grade"]),
            14.5
        )

        self.assertNotIn(
            "session_id", rows[0]
        )

    def test_actual_dashboard_data(self):

        performance = load_model_performance()

        self.assertEqual(
            len(performance), 2
        )

        self.assertEqual(

            set(performance["Mode"]),

            {"early", "later"}
        )

        self.assertTrue(

            (performance["Test_MAE"] >= 0).all()
        )

    def test_risk_consistency(self):

        result = generate_prediction(
            self.sample,
            "early"
        )

        self.assertEqual(

            result["at_risk"],

            result["predicted_grade"] < 10
        )

    def test_target_leakage_rejection(self):

        with self.assertRaises(ValueError):

            generate_prediction(

                {
                    **self.sample,
                    "G3": 20
                },

                "early"
            )

    def test_history_page_failure(self):

        with patch(

            "views.history.get_prediction_history",

            side_effect=RuntimeError(
                "Simulated database outage"
            )
        ):

            self.navigate("History")

        self.assertEqual(
            len(self.app.exception), 0
        )

        self.assertTrue(

            any(

                "temporarily unavailable"
                in warning.value

                for warning in self.app.warning
            )
        )

    def test_dashboard_failure(self):

        with patch(

            "views.dashboard.load_model_performance",

            side_effect=RuntimeError(
                "Simulated missing report"
            )
        ):

            self.navigate("Model Dashboard")

        self.assertEqual(
            len(self.app.exception), 0
        )

        self.assertTrue(

            any(

                "evaluation data is unavailable"
                in error.value

                for error in self.app.error
            )
        )


if __name__ == "__main__":

    unittest.main()
