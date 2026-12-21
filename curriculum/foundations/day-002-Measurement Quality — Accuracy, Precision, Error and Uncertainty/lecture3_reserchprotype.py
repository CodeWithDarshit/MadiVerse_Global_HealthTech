
import math

# SYSTEM A: Simple Measurement Validator

def validate_simple(record):
    errors = []

    if "value" not in record:
        errors.append("Missing value")

    if not record.get("unit"):
        errors.append("Missing unit")

    value = record.get("value")

    if (
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        or not math.isfinite(value)
    ):
        errors.append("Invalid numerical value")

    return errors

# SYSTEM B: Structured Measurement Validator

def validate_structured(record):
    errors = validate_simple(record)

    required_fields = [
        "timestamp",
        "instrument_id",
        "quality_flag"
    ]

    for field in required_fields:
        if not record.get(field):
            errors.append(f"Missing metadata: {field}")

    return errors

# TEST DATA

simple_record = {
    "value": 37.2,
    "unit": "degC"
}

structured_record = {
    "value": 37.2,
    "unit": "degC",
    "timestamp": None,
    "instrument_id": None,
    "calibration_reference": None,
    "uncertainty_value": None,
    "quality_flag": "not_validated"
}

# RUN EXPERIMENT

print("SYSTEM A RESULTS")
print(validate_simple(simple_record))

print("\nSYSTEM B RESULTS")
print(validate_structured(structured_record))