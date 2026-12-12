# Nilavu Clinicsoft – AI Prompt Teardown and Verification Report

## 1. Introduction

This project examines five AI-assisted software development tasks related to clinic management software. The main objective was to evaluate AI-generated code, identify incorrect assumptions, improve the implementations and verify the corrected solutions through execution and testing.

AI tools can help developers write code quickly, but their responses are not always correct. Generated code may contain unsupported methods, incorrect date handling, security weaknesses or configuration mistakes.

For this project, five different scenarios were examined. Each scenario involved reviewing an original AI-generated solution, identifying its limitations, developing a corrected implementation and recording the verification results.

The project also focused on responsible AI usage, patient-data privacy, security and independent human verification.

## 2. Analysis of the Five AI-Assisted Tasks

### Pair 1 – Patient Age Calculation

**Problem:**

The task was to calculate a patient's age in completed years on a specified date.

**Original issue:**

The original calculation used elapsed days divided by 365. This approach can produce incorrect ages because calendar years do not always contain exactly 365 days.

**Corrected approach:**

The corrected implementation uses calendar-based calculations. It compares the birth month and day with the reference date to determine whether the birthday has occurred during that year.

**Verification:**

The original and corrected Python scripts were executed. Boundary cases were checked for the day before, the birthday itself and the day after the birthday.

**Learning:**

Date calculations should use calendar rules rather than approximate day counts when calculating completed years.

### Pair 2 – Patient Data Anonymization

**Problem:**

The task was to remove patient-identifying information from appointment data before sharing analytics with an external vendor.

**Original issue:**

The original AI-generated code attempted to use `df.anonymize()`. This is not a standard Pandas DataFrame method.

Additionally, hashing names and phone numbers alone does not guarantee anonymity. Other attributes, such as dates of birth, PIN codes and appointment identifiers, can contribute to re-identification.

**Corrected approach:**

The corrected implementation:
- Reads appointment data using Pandas.
- Generalizes visit dates into calendar months.
- Aggregates appointment counts by month.
- Suppresses groups containing fewer than five appointments.
- Exports only aggregate columns.

**Verification:**

The supplied dataset contained two appointments in November 2026. Because the configured minimum group size was five, the group was suppressed.

The execution output confirmed:
- Export columns: `visit_month`, `appointment_count`.
- Export rows: 0.
- Small groups suppressed: counts below 5.

This was the expected result.

**Learning:**

Removing direct identifiers is not sufficient. Privacy reviews must also consider indirect identifiers and re-identification risks.

### Pair 3 – Appointment Reminder Timezone

**Problem:**

The task was to send SMS reminders two hours before appointments stored in Indian Standard Time (IST).

**Original issue:**

The original JavaScript implementation used JavaScript Date parsing without explicitly handling the clinic timezone.

JavaScript interpreted the date-time string according to the server's local timezone. Consequently, the result could change depending on whether the server was running in UTC or Asia/Kolkata.

**Corrected approach:**

The corrected implementation explicitly converts IST (UTC+05:30) into UTC before calculating reminder times.

**Verification:**

The implementation was tested under both UTC and Asia/Kolkata server timezone configurations.

For an appointment on 14 November 2026 at 09:30 IST:

- Expected appointment UTC: 04:00.
- Expected reminder UTC: 02:00.

Both server configurations produced the same expected UTC timestamps.

Additional testing covered 13, 14 and 15 November 2026 and a midnight boundary case.

**Learning:**

Applications should explicitly handle timezones instead of depending on server-local timezone settings.

### Pair 4 – Laboratory Report Upload Failure

**Problem:**

A 3.4 MB laboratory PDF upload failed with HTTP 413 Request Entity Too Large.

**Original issue:**

The original AI response incorrectly suggested that the PDF was corrupted and should be exported again.

However, HTTP 413 indicates that the request body exceeded a configured request-size limit.

**Corrected approach:**

The Nginx configuration was updated with:

`client_max_body_size 10m;`

This permits request bodies up to 10 MB at the Nginx level.

The existing upload route and upstream destination were preserved.

**Verification:**

Testing was performed using Docker Desktop and the `nginx:alpine` image.

| Test | Expected result | Actual result |
|---|---|---|
| Nginx configuration validation | Successful | Successful |
| 3.4 MB synthetic upload | HTTP 200 | HTTP 200 |
| 11 MB synthetic upload | HTTP 413 | HTTP 413 |

All three checks passed.

**Limitations:**

The tests used synthetic payloads and a temporary Nginx endpoint. The original patient PDF and production Flask application were not tested.

The Flask upload limit and production configuration still require verification.

**Learning:**

Developers should investigate the actual error before changing files or assuming that an uploaded document is corrupted.

### Pair 5 – Stable Patient Matching Key

**Problem:**

The task was to generate a stable key using patient name, date of birth and phone number so duplicate registrations could be matched across separate runs.

**Original issue:**

The original AI-generated solution used Python's built-in `hash()` function and incorrectly claimed that its output would remain identical across every process and server.

Python hash randomization means built-in hash values should not be used as permanent identifiers.

**Corrected approach:**

The corrected implementation uses HMAC-SHA256 with a protected secret.

It also includes:
- Consistent input normalization.
- Date validation.
- Environment-based secret handling.
- Deterministic key generation.

**Verification:**

Five automated unit tests were executed:

1. Same input produces the same key.
2. Normalized equivalent input produces the same key.
3. Changed input produces a different key.
4. Invalid dates are rejected.
5. Missing secrets are rejected.

All five tests passed.

**Learning:**

Stable identifiers require an appropriate cryptographic approach and secure secret management. HMAC keys are pseudonymous identifiers, not anonymous data.

## 3. Comparison of Original and Corrected Approaches

| Pair | Original problem | Corrected approach |
|---|---|---|
| 1 | Approximate age calculation | Calendar-based calculation |
| 2 | Unsupported anonymization method | Monthly aggregation and suppression |
| 3 | Server-dependent timezone parsing | Explicit IST-to-UTC conversion |
| 4 | Incorrect PDF corruption diagnosis | Nginx request-size configuration |
| 5 | Unstable built-in hash() | HMAC-SHA256 |

The comparison demonstrates that AI-generated code must be evaluated against actual programming language behaviour, application requirements and security considerations.

## 4. Verification Strategy

Verification was an important part of this project.

Instead of accepting AI responses directly, the corrected implementations were checked using execution outputs, boundary cases, configuration validation and automated unit tests.

The verification methods included:

- Executing original and corrected Python scripts.
- Comparing outputs for age-calculation boundary cases.
- Inspecting CSV exports and suppression behaviour.
- Running JavaScript tests under different server timezone settings.
- Testing Nginx configuration using `nginx -t`.
- Sending synthetic upload requests of different sizes.
- Running five automated Python unit tests.

The evidence files were stored inside the corresponding pair folders.

Testing confirmed the documented local results. However, successful local tests do not automatically establish production readiness.

## 5. Privacy and Security Considerations

Because the project involves clinic software, patient privacy and security were important considerations.

The work followed these principles:

1. Avoid using real patient information in AI prompts and test data.
2. Use fictional data for implementation and verification.
3. Do not expose API keys, passwords or other credentials.
4. Protect HMAC secrets using environment variables or a secure secrets manager.
5. Consider indirect identifiers when preparing analytics.
6. Preserve authentication, authorization and file-validation checks.
7. Avoid claiming that hashing or aggregation guarantees anonymity.

In particular, HMAC-generated identifiers
pseudonymous identifiers and should not be treated as anonymous data. Access to the secret key must be restricted to authorized application components.

## 6. AI Usage Disclosure

AI tools were used across the five tasks for code review, debugging, implementation suggestions and documentation.

The original AI-generated outputs were reviewed rather than accepted without verification. Incorrect assumptions and unsupported methods were identified and corrected.

The tools used included Claude, GitHub Copilot Chat and ChatGPT. For tasks where the exact AI tool was not recorded, this limitation is disclosed in the separate AI usage log.

The detailed interaction record is maintained in `ai-use-log.md`.

## 7. Human Responsibility and Limitations

The developer remained responsible for reviewing, correcting and testing the generated implementations.

AI-generated suggestions were treated as assistance rather than authoritative solutions.

The verification results demonstrate successful local testing of the documented scenarios. However, production deployment, real patient-data handling and integration with the actual clinic environment require additional validation.

## 8. Conclusion

This project demonstrated how AI-assisted software development can improve development workflows while also introducing incorrect assumptions and potential security risks.

Through five clinic-software scenarios, the original approaches were reviewed, corrected and tested.

The project highlighted the importance of independent verification, secure coding practices, privacy protection and responsible AI usage.

The main learning was that AI can support software developers, but the developer must understand the generated code, identify mistakes and take responsibility for the final implementation.