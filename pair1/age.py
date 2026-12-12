from datetime import date

def age_years(dob: date, on: date) -> int:
    return on.year - dob.year - (
        (on.month, on.day) < (dob.month, dob.day)
    )

dob = date(2016, 11, 13)

print("Day before birthday:",
      age_years(dob, date(2026, 11, 12)))

print("On birthday:",
      age_years(dob, date(2026, 11, 13)))

print("Day after birthday:",
      age_years(dob, date(2026, 11, 14)))
