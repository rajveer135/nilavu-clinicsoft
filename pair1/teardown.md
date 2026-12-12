# Pair 1 – Age Calculation

## 1. Original task

Calculate a person's age in completed years on a specified date.

## 2. Initial first guess

Retrospective first guess: the calculation might fail around
birthday boundaries if it uses elapsed days rather than
calendar years.

This is a retrospective reconstruction, not a note recorded
before execution.

## 3. Original implementation and observed failure

The original function was:

    def age_years(dob, on):
        return (on - dob).days // 365

The implementation divides elapsed days by 365.
This does not reliably calculate completed calendar years.

## 4. Rewritten prompt

I am using Python 3.

Write an age calculation function that accepts a date of
birth and a specified calculation date, both as datetime.date
objects.

Calculate completed calendar years. Do not divide elapsed
days by 365.

Test these cases:
1. The day before the birthday.
2. The birthday itself.
3. The day after the birthday.

Show the actual output for each test.

## 5. Corrected implementation

The corrected function calculates the year difference and
subtracts one when the birthday has not yet occurred in
the specified year.

    def age_years(dob, on):
        return on.year - dob.year - (
            (on.month, on.day) < (dob.month, dob.day)
        )

## 6. Execution evidence

Original implementation:

    Day before birthday: 10
    On birthday: 10
    Day after birthday: 10

Corrected implementation:

    Day before birthday: 9
    On birthday: 10
    Day after birthday: 10

## 7. Test comparison

| Test | Original | Corrected | Expected |
|---|---:|---:|---:|
| Day before birthday | 10 | 9 | 9 |
| On birthday | 10 | 10 | 10 |
| Day after birthday | 10 | 10 | 10 |

The original implementation failed the day-before-birthday
test. The corrected implementation passed all three tests.

## 8. Verification

Both Python scripts were executed locally.

The original and corrected outputs were saved separately:

- evidence/original-output.txt
- evidence/fixed-output.txt

## 9. Limitations

These tests verify ordinary birthday boundaries.
A separate policy and tests are needed for leap-day birthdays.
The implementation also assumes valid date inputs.

## 10. Conclusion

The original elapsed-days calculation was unsuitable for
calculating completed calendar years.

The corrected calendar-based implementation passed all
three supplied boundary tests.
