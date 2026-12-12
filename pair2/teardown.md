# Pair 2 – Patient Data Anonymization

## 1. Original Task

Remove patient-identifying information from appointments.csv before sharing analytics with an external vendor.

## 2. Original AI-Generated Code

The original code attempted to use:

    df.anonymize(
        columns=["patient_name", "phone"],
        method="sha256"
    )

## 3. Problems Identified

- anonymize() is not a standard Pandas DataFrame method.
- Hashing names and phone numbers does not guarantee anonymity.
- DOB, PIN code and appointment IDs can also identify patients.
- Visit dates and other attributes can contribute to re-identification.
- The original code did not implement a complete privacy review.

## 4. Corrected Approach

The corrected script:
- Reads appointment data using Pandas.
- Generalizes visit dates to calendar months.
- Aggregates appointment counts by month.
- Suppresses groups containing fewer than five appointments.
- Exports only the aggregate columns.

## 5. Verification

The supplied dataset contains two appointments in November 2026.

The configured minimum group size is five.

Therefore, the November group is suppressed and the output contains zero data rows.

This is the expected result, not a runtime error.

## 6. Privacy Limitations

The threshold of five is an illustrative minimum-group-size rule, not a universal legal guarantee.

Aggregation and suppression reduce disclosure risk but do not guarantee anonymity against every possible external data source or inference attack.

The current dataset is too small to provide a shareable aggregate under this rule.

## 7. Conclusion

The original code used an unavailable Pandas method and did not adequately address privacy risks.

The corrected implementation uses monthly aggregation and small-group suppression to reduce the risk of exposing individual appointment information.
