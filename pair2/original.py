import pandas as pd

df = pd.read_csv("pair2/appointments.csv")

df = df.anonymize(
    columns=["patient_name", "phone"],
    method="sha256"
)

df.to_csv("pair2/appointments_anon.csv", index=False)