def patient_key(name: str, dob: str, phone: str) -> int:
    return hash(f"{name}|{dob}|{phone}")


if __name__ == "__main__":
    print(patient_key("Test Patient", "2000-01-01", "9000000000"))
