
import json

from pathlib import Path
from numbers import Integral

PACKAGE_ROOT = Path(__file__).resolve().parents[1]


def validate_input(data, mode):

    if mode not in ("early", "later"):
        raise ValueError("Mode must be early or later.")

    if not isinstance(data, dict):
        raise TypeError("Input must be a dictionary.")

    schema_path = (
        PACKAGE_ROOT
        / "schemas"
        / f"{mode}_input_schema.json"
    )

    with open(schema_path, encoding="utf-8") as file:
        schema = json.load(file)

    required = set(schema["required"])
    provided = set(data)

    missing = required - provided
    unexpected = provided - required

    if missing:
        raise ValueError(
            f"Missing fields: {sorted(missing)}"
        )

    if unexpected:
        raise ValueError(
            f"Unexpected fields: {sorted(unexpected)}"
        )

    validated = {}

    for field, spec in schema["properties"].items():

        value = data[field]

        if spec["type"] == "integer":

            if isinstance(value, bool) or not isinstance(
                value, Integral
            ):
                raise ValueError(
                    f"{field} must be an integer."
                )

            if not spec["minimum"] <= value <= spec["maximum"]:
                raise ValueError(
                    f"{field} is outside the allowed range."
                )

            validated[field] = int(value)

        elif spec["type"] == "string":

            if not isinstance(value, str):
                raise ValueError(
                    f"{field} must be a string."
                )

            value = value.strip().lower()

            if value not in spec["enum"]:
                raise ValueError(
                    f"{field} must be yes or no."
                )

            validated[field] = value

    return validated
