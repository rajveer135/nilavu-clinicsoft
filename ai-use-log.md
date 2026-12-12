AI tools were used to assist with code review, debugging, implementation suggestions and documentation across five clinic-software tasks.

AI-generated outputs were reviewed and corrected before being used. The corrected implementations were executed and tested locally where applicable.

No real patient information or confidential credentials were intentionally included in the recorded test implementations.

Interaction Log

Pair

AI Tool

Prompt / Task

Output Summary

Kept, Changed or Rejected

Evidence

1

AI assistance (tool name not recorded)

Calculate a patient's age in completed years on a specified date.

Original approach divided elapsed days by 365.

Replaced approximate calculation with calendar-based age calculation.

pair1/evidence/

2

AI assistance (tool name not recorded)

Remove patient-identifying information from appointment data before sharing analytics.

Suggested df.anonymize(), which is not a standard Pandas method.

Replaced with monthly aggregation and suppression of groups below five.

pair2/evidence/execution-output.txt

3

Claude

Send an SMS reminder two hours before an appointment stored in clinic local time (IST).

Used JavaScript Date parsing without explicit timezone handling.

Replaced with explicit IST-to-UTC conversion and timezone testing.

pair3/evidence/

4

AI assistance (tool name not recorded)

Diagnose and correct a 413 error affecting a 3.4 MB laboratory PDF upload.

Incorrectly suggested PDF corruption.

Corrected the Nginx request-size configuration and tested synthetic uploads.

pair4/evidence/execution-output.txt

5A - Original approach

GitHub Copilot Chat

Generate a stable key from patient name, date of birth and phone number for matching registrations across runs.

Suggested Python built-in hash() and incorrectly claimed permanent stability.

Rejected built-in hash and retained the general matching requirement.

pair5/evidence/original-output.txt

5B - Corrected approach

ChatGPT

Analyse the Pair 5 task, correct the implementation and verify the result.

Suggested HMAC-SHA256, normalization, secret handling and automated tests.

Used HMAC-SHA256 with environment-based secret handling and five automated tests.

pair5/evidence/execution-output.txt

Detailed Verification Record

Pair 1 – Age Calculation

AI assistance was used to review the original calculation and develop a calendar-based alternative.

Human verification included:

Executing the original script.

Executing the corrected script.

Checking the day before the birthday.

Checking the birthday.

Checking the day after the birthday.

Pair 2 – Patient Data Anonymization

AI assistance was used to identify the unsupported Pandas method and consider indirect identifiers.

Human verification included:

Inspecting the supplied CSV.

Executing the corrected script.

Checking the exported columns and row count.

Confirming suppression of groups below five.

The output contained zero data rows because the supplied group contained only two appointments.

Pair 3 – Appointment Reminder

The original AI tool was Claude.

The original JavaScript timezone assumption was reviewed and corrected.

Human verification included:

Testing under UTC.

Testing under Asia/Kolkata.

Testing corrected code under both configurations.

Testing a midnight boundary.

Testing three appointment dates.

The corrected implementation produced consistent UTC timestamps.

Pair 4 – Laboratory Report Upload

AI assistance was used to investigate the HTTP 413 error and correct the Nginx request-size configuration.

Human verification included:

Running Nginx configuration validation.

Testing a 3.4 MB synthetic upload.

Testing an 11 MB synthetic upload.

The first upload returned HTTP 200 and the second returned HTTP 413.

Production Nginx and Flask verification remain pending.

Pair 5 – Stable Patient Matching Key

GitHub Copilot Chat generated the original approach using Python built-in hash().

ChatGPT assisted with the corrected HMAC-SHA256 implementation.

Human verification included:

Comparing independent original executions.

Comparing corrected executions.

Running five automated unit tests.

Checking invalid dates and missing secrets.

All five automated tests passed.

Privacy and Security Disclosure

The project used fictional test data for verification.

No real patient names, health information, phone numbers, dates of birth, ABHA numbers or credentials were used in the test implementation.

HMAC-generated keys are pseudonymous rather than anonymous. The secret must remain protected.

Patient-identifiable information and credentials must not be included in AI prompts or public logs.

Human Responsibility

AI outputs were treated as suggestions rather than authoritative answers.

The developer reviewed generated code, identified incorrect assumptions, changed the implementations and checked the available execution evidence.

Local verification does not establish production readiness.

Final Disclosure

AI assistance was used for code review, debugging, implementation suggestions and documentation across all five project tasks.

The final implementations and their recorded test results were reviewed before submission. Remaining production limitations are explicitly documented.