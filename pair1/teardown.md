# Pair 1 – Age Calculation

## Original task
Calculate a person's age on a specified date.

## Code review
The function `age_years()` calculates the difference between the current year and the birth year. It then checks whether the birthday has occurred yet in the specified year.

## Boundary testing

Three test cases were executed:

1. Day before birthday: 9 years.
2. On birthday: 10 years.
3. Day after birthday: 10 years.

## Verification
The script was executed locally using Python. All three expected outputs matched the actual outputs.

## Conclusion
The age calculation correctly handles birthday boundaries for the tested dates.