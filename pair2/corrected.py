import pandas as pd

df = pd.read_csv("pair2/appointments.csv")

# Generalize visit dates to month
df["visit_month"] = pd.to_datetime(
    df["visit_date"]
).dt.to_period("M").astype(str)

# Aggregate appointment counts by month
result = (
    df.groupby("visit_month")
    .size()
    .reset_index(name="appointment_count")
)

# Suppress groups smaller than 5
result = result[
    result["appointment_count"] >= 5
]

result.to_csv(
    "pair2/appointments_aggregate.csv",
    index=False
)

print(result)
print("Export columns:", list(result.columns))
print("Export rows:", len(result))
print("Small groups suppressed: counts below 5")
