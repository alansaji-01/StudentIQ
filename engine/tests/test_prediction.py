
import unittest
import math

from studentiq.validation import validate_input
from studentiq.integrity import verify_integrity

from studentiq.prediction import (
    predict_grade,
    load_model,
    prepare_features
)


class StudentIQTests(unittest.TestCase):

    def setUp(self):

        self.early = {

            "studytime": 2,
            "traveltime": 1,
            "failures": 0,
            "schoolsup": "no",
            "famsup": "yes",
            "paid": "no",
            "activities": "yes",
            "higher": "yes",
            "internet": "yes"
        }

        self.later = {

            **self.early,
            "G1": 12,
            "G2": 14
        }

    def test_integrity(self):

        self.assertTrue(verify_integrity())

    def test_early_model_load(self):

        self.assertIsNotNone(load_model("early"))

    def test_later_model_load(self):

        self.assertIsNotNone(load_model("later"))

    def test_early_prediction(self):

        result = predict_grade(self.early, "early")

        grade = result["predicted_grade"]

        self.assertTrue(math.isfinite(grade))

        self.assertTrue(0 <= grade <= 20)

    def test_later_prediction(self):

        result = predict_grade(self.later, "later")

        grade = result["predicted_grade"]

        self.assertTrue(math.isfinite(grade))

        self.assertTrue(0 <= grade <= 20)

    def test_missing_field(self):

        data = self.early.copy()

        del data["studytime"]

        with self.assertRaises(ValueError):

            validate_input(data, "early")

    def test_invalid_category(self):

        data = {
            **self.early,
            "internet": "unknown"
        }

        with self.assertRaises(ValueError):

            validate_input(data, "early")

    def test_invalid_numeric_range(self):

        data = {
            **self.early,
            "studytime": 10
        }

        with self.assertRaises(ValueError):

            validate_input(data, "early")

    def test_target_leakage(self):

        data = {
            **self.early,
            "G3": 20
        }

        with self.assertRaises(ValueError):

            validate_input(data, "early")

    def test_absences_excluded(self):

        data = {
            **self.early,
            "absences": 10
        }

        with self.assertRaises(ValueError):

            validate_input(data, "early")

    def test_early_grade_leakage(self):

        data = {
            **self.early,
            "G2": 15
        }

        with self.assertRaises(ValueError):

            validate_input(data, "early")

    def test_repeated_prediction(self):

        first = predict_grade(self.early, "early")

        second = predict_grade(self.early, "early")

        self.assertEqual(first, second)

    def test_invalid_mode(self):

        with self.assertRaises(ValueError):

            validate_input(self.early, "invalid")

    def test_boolean_rejected(self):

        data = {
            **self.early,
            "studytime": True
        }

        with self.assertRaises(ValueError):

            validate_input(data, "early")

    def test_risk_consistency(self):

        for mode, data in [
            ("early", self.early),
            ("later", self.later)
        ]:

            result = predict_grade(data, mode)

            self.assertEqual(
                result["at_risk"],
                result["predicted_grade"] < 10
            )

    def test_feature_preparation(self):

        for mode, data in [
            ("early", self.early),
            ("later", self.later)
        ]:

            frame = prepare_features(data, mode)

            model = load_model(mode)

            self.assertEqual(
                list(frame.columns),
                list(model.feature_names_in_)
            )


if __name__ == "__main__":

    unittest.main()
