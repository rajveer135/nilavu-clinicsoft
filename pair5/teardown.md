# Pair 5 - Stable Patient Key

## Problem

The original Copilot Chat prompt requested a stable
key using name, date of birth and phone number.

The generated implementation used Python's built-in
hash() function.

The AI incorrectly claimed that hash() produces
the same result across every run and server.

## Root Cause

Python randomizes string hash values between
independent processes by default.

Therefore, the same input can produce different
hash values across separate Python executions.

The built-in hash() function is not suitable
for permanent identifiers or database matching
across independent runs.

## Fix

The corrected implementation uses HMAC-SHA256
with a securely stored secret key.

The implementation:
- Normalizes input consistently.
- Uses SHA-256 through the HMAC module.
- Reads the secret from an environment variable.
- Rejects missing secrets.
- Validates the date of birth.
- Returns a fixed-length hexadecimal string.

The secret must be shared securely across
all job instances that need to generate
matching keys.

## Verification

### Original Implementation

The original implementation was executed twice
using the same fictional input.

First output:
-4264406258758893135

Second output:
-8215627870204995949

The results were different.

This confirmed that the original implementation
did not provide stable identifiers.

### Corrected Implementation

The corrected implementation was executed twice
using the same input and secret.

Both executions returned:

461eb7e7868bb125a032472e3aadf3e39049b76dbd9ac3715496c317737509ac

The results were identical.

### Automated Tests

Five automated tests were executed.

1. Same input produces the same key.
2. Normalized input produces the same key.
3. Changed input produces a different key.
4. Missing secret is rejected.
5. Invalid date is rejected.

Result:
All five tests passed.

## Security and Privacy

Patient information must never be entered into
AI prompts or exposed in public logs.

The HMAC secret must be stored in a secure
secrets manager or protected environment configuration.

It must not be committed to GitHub or source code.

HMAC-generated keys are pseudonymous identifiers.
They are not anonymous data and must still be
protected as sensitive information.

Secret rotation must be planned carefully because
changing the secret changes the generated keys.
Existing records may require a controlled migration.

Access to generated identifiers must be restricted.

## Limitations

Stable matching depends on:
- The same secret being available.
- Consistent normalization rules.
- Consistent input values.

The implementation does not establish that two
registrations belong to the same real person.

The matching process requires additional validation
and an approved duplicate-registration workflow.

## Conclusion

The original AI answer incorrectly claimed that
Python's built-in hash() is deterministic across runs.

The original code was tested and produced different
results for identical input.

The corrected HMAC-SHA256 implementation produced
identical keys across independent executions.

All five automated tests passed.

The corrected approach is suitable for generating
stable pseudonymous matching keys when the secret
and normalization rules are consistently maintained.
