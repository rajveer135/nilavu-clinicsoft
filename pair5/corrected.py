import hashlib
import hmac
import json
import os
from datetime import date


def patient_key(name: str, dob: str, phone: str) -> str:
    secret = os.environ.get("PATIENT_KEY_SECRET")

    if not secret:
        raise ValueError("PATIENT_KEY_SECRET is not configured")

    if not name.strip():
        raise ValueError("Name cannot be empty")

    normalized_name = " ".join(name.strip().casefold().split())
    normalized_dob = date.fromisoformat(dob).isoformat()
    normalized_phone = "".join(
        char for char in phone if char.isdigit()
    )

    if not normalized_phone:
        raise ValueError("Phone number is invalid")

    payload = json.dumps(
        [normalized_name, normalized_dob, normalized_phone],
        separators=(",", ":"),
        ensure_ascii=False
    ).encode("utf-8")

    return hmac.new(
        secret.encode("utf-8"),
        payload,
        hashlib.sha256
    ).hexdigest()


if __name__ == "__main__":
    print(patient_key(
        "Test Patient",
        "2000-01-01",
        "9000000000"
    ))
