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

In particular, HMAC-generated identifiers are pseudonymous identifiers and should not be treated as anonymous data. Access to the secret key must be restricted to authorized application components.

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
## 9. Static First-Pass Review of Original Solutions

The following observations were recorded by reading the five original files without executing them during this review.

| Pair | Initial observation | Suspected failure |
|---|---|---|
| 1 | Dividing elapsed days by 365 is an approximation. | Incorrect age around birthdays and leap years. |
| 2 | The anonymize() method may not exist in standard Pandas. | Unsupported API and insufficient privacy protection. |
| 3 | The JavaScript Date constructor does not specify IST. | Results may depend on the server timezone. |
| 4 | The AI blamed PDF corruption despite an HTTP 413 response. | Incorrect diagnosis and unsafe prompt containing sensitive information. |
| 5 | Python hash() is used as a permanent identifier. | Hash randomization makes it unsuitable for stable cross-process identifiers. |

These observations were initial technical suspicions based on source inspection. They were subsequently evaluated against execution evidence and corrected implementations.

## 10. Rewritten Prompts for All Five Tasks

The following prompts improve the original requests by specifying the programming environment, input requirements, expected behaviour, important rules and verification tests.

### Pair 1 – Patient Age Calculation

**Rewritten prompt:**

I am developing a clinic management application using Python 3.14.7. Write a function that calculates a patient's age in completed calendar years.

Input:
- Date of birth as a Python date object.
- Reference date as a Python date object.

Requirements:
1. Do not calculate age by dividing elapsed days by 365.
2. Account for birthdays and leap years.
3. Return the age in completed years.
4. Handle invalid or impossible date inputs appropriately.
5. Explain the calculation.

Tests required:
- One day before the birthday.
- On the birthday.
- One day after the birthday.
- A leap-year birth date.
- A reference date before the date of birth.

Do not invent requirements for the treatment of February 29 birthdays. State the convention used or ask for clarification.

### Pair 2 – Patient Data Anonymization

**Rewritten prompt:**

I am developing a clinic appointment analytics export using Python and Pandas.

The input is a CSV file containing appointment records. The known identifying columns include patient_name and phone.

Requirements:
1. Inspect the actual CSV column structure before writing transformations.
2. Do not assume that a method such as df.anonymize() exists in standard Pandas.
3. Do not export patient names, phone numbers or other direct identifiers.
4. Generalize appointment dates into calendar months where appropriate.
5. Aggregate appointment counts by month.
6. Suppress groups containing fewer than five appointments.
7. Export only the approved aggregate columns: visit_month and appointment_count.
8. Consider indirect identification and re-identification risks.
9. Never claim that hashing alone guarantees anonymity.

Tests required:
- Verify the exported column names.
- Verify that groups below five are suppressed.
- Verify that qualifying groups are retained.
- Verify that direct patient identifiers are not exported.
- Inspect the output CSV.

Use the actual installed Pandas version if available. Do not invent a version or unsupported API.

### Pair 3 – Appointment Reminder Timezone

**Rewritten prompt:**

I am developing appointment reminder functionality using JavaScript and Node.js 26.15.0.

Appointment input:
- Date: YYYY-MM-DD.
- Time: HH:mm.
- Clinic timezone: Asia/Kolkata.
- Reminder interval: Two hours before the appointment.

Requirements:
1. Treat the appointment date and time as IST, not as the server's local timezone.
2. Convert the appointment instant correctly to UTC.
3. Calculate the reminder instant two hours before the appointment.
4. Do not depend on the server timezone.
5. Explain the timezone conversion.

Tests required:
- Run the function with TZ=UTC.
- Run the same function with TZ=Asia/Kolkata.
- Use the appointment 14 November 2026 at 09:30 IST.
- Print the appointment time and reminder time in IST in both runs.
- Print the corresponding UTC timestamps.
- Confirm that both environments produce identical instants.
- Include a midnight boundary test.

### Pair 4 – Laboratory Report Upload Failure

**Rewritten prompt:**

I am troubleshooting an Nginx upload failure in a clinic management application.

Environment:
- Nginx reverse proxy.
- Upstream application: http://127.0.0.1:5000.
- Upload route: /upload.
- Existing HTTPS listener: 8443.
- Synthetic laboratory PDF size: 3.4 MB.
- Observed response: HTTP 413 Request Entity Too Large.

Requirements:
1. Explain what HTTP 413 indicates.
2. Inspect the supplied Nginx configuration.
3. Identify whether the request-size limit may be responsible.
4. Suggest a suitable Nginx client_max_body_size configuration.
5. Preserve the existing upload route, HTTPS listener and upstream destination.
6. Explain that the application may also have its own upload-size limit.
7. Do not assume that the PDF is corrupted without evidence.

Security requirements:
- Use fictional patient information only.
- Exclude patient names and medical test results.
- Never include AWS access keys, secret keys, passwords or tokens.
- Replace internal URLs and sensitive infrastructure details with placeholders unless essential.
- Do not request real patient documents.

Tests required:
- Validate the Nginx configuration.
- Test a synthetic 3.4 MB upload.
- Test a synthetic 11 MB upload.
- Confirm the expected HTTP responses.
- Clearly distinguish local test results from production validation.

### Pair 5 – Stable Patient Matching Key

**Rewritten prompt:**

I am developing a patient-matching function using Python 3.14.7.

Input:
- Patient name.
- Date of birth in YYYY-MM-DD format.
- Phone number.

Requirements:
1. Do not use Python's built-in hash() as a permanent patient identifier.
2. Implement deterministic HMAC-SHA256 key generation.
3. Obtain the HMAC secret from an environment variable.
4. Never hardcode or print the secret.
5. Normalize input consistently before generating the key.
6. Validate the date of birth.
7. Reject missing or invalid secrets.
8. Explain why HMAC-generated identifiers are pseudonymous rather than anonymous.

Tests required:
- Same input produces the same key.
- Equivalent normalized input produces the same key.
- Changed input produces a different key.
- Invalid dates are rejected.
- Missing secrets are rejected.
- Separate Python processes using the same protected secret produce the same key.

Use fictional patient data for all examples.


## 11. Pair 4 – Sensitive Data and Credential Analysis

The original Pair 4 prompt contained several categories of information that should not have been shared with an AI tool.

The following analysis identifies the information and explains the associated risks.

| Information in original prompt | Why it should not be included |
|---|---|
| Patient details | May directly or indirectly identify a patient and expose personal information. |
| Laboratory report details | May reveal confidential medical information. |
| Patient test results | Health information should be protected and must not be unnecessarily disclosed. |
| AWS access credentials | Access keys and secret keys may allow unauthorized access to cloud resources. |
| Internal upload URL | May expose private endpoints, infrastructure details or sensitive URL parameters. |
| Internal server addresses | May reveal internal network structure and application infrastructure. |
| Internal configuration details | May expose implementation details useful to an attacker if disclosed unnecessarily. |

The original file contained redaction placeholders. Therefore, the exact patient values, credentials and internal URL cannot be identified from the available evidence.

### Information that can safely be retained

The following technical information is useful for troubleshooting when appropriately sanitized:

- File size: 3.4 MB.
- HTTP response: 413 Request Entity Too Large.
- Nginx is used as a reverse proxy.
- A sanitized example of the upload location configuration.
- A fictional upstream address and test environment.

### Safer prompt preparation

Before submitting a technical question to an AI tool:

1. Replace patient names and identifiers with fictional placeholders.
2. Remove medical reports and actual test results.
3. Remove AWS access keys, secret keys, passwords and tokens.
4. Replace internal URLs and server addresses with safe placeholders.
5. Retain only the technical information needed to reproduce the problem.
6. Use synthetic documents and test data.

### Human responsibility

The developer is responsible for checking prompts before sharing them with AI tools. Redacting information after a prompt has already been submitted does not undo its disclosure.

The exact data-handling requirements depend on the organization's policies, applicable privacy rules and the AI service's approved data-handling arrangements.

## 12. Primary Documentation References and Fact-Checking

The technical claims in this report were checked against official documentation wherever applicable.

| Pair | Claim checked | Primary documentation |
|---|---|---|
| 1 | Python date objects support calendar-based date arithmetic. | https://docs.python.org/3.14/library/datetime.html |
| 2 | Pandas DataFrame API and CSV export behaviour. | https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html |
| 2 | DataFrame CSV export and index handling. | https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.to_csv.html |
| 3 | JavaScript Date objects use timestamps and local timezone interpretation for local components. | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date |
| 4 | Nginx client_max_body_size controls the maximum request-body size and can produce HTTP 413. | https://nginx.org/en/docs/http/ngx_http_core_module.html |
| 5 | Python string and bytes hash values are randomized between separate processes by default. | https://docs.python.org/3.14/reference/datamodel.html |
| 5 | Python provides HMAC functionality and SHA-256 support. | https://docs.python.org/3.14/library/hmac.html |

### Fact-check findings

1. Pair 1: Python documentation confirms calendar date objects and date arithmetic. The application must still implement completed-age logic correctly.
2. Pair 2: The documented standard DataFrame API provides supported data operations. The original anonymize() call was not established as a standard DataFrame method. The corrected script was executed, and the output confirmed that groups below five were suppressed. The supplied dataset contained only two appointments, resulting in zero exported data rows.
3. Pair 3: JavaScript Date documentation explains that local timezone interpretation depends on the host environment. Explicit timezone handling is therefore necessary.
4. Pair 4: Nginx documentation confirms that requests exceeding client_max_body_size receive HTTP 413.
5. Pair 5: Python documentation confirms hash randomization for strings and bytes across separate invocations. The HMAC module documents keyed hashing functionality.

### Verification limitations

Documentation supports the language and configuration claims, but it does not independently prove that this project's application is production-ready.

The actual local execution outputs and test evidence are maintained in the corresponding pair folders.


## 13. Five Rules for Prompting About Health-Software Code

The five scenarios demonstrated that AI prompts must be clear, technically specific and privacy-conscious.

### Rule 1 – Specify the exact requirement and boundary conditions

Do not ask AI to calculate or process data without defining the expected behaviour.

Pair 1 demonstrated why date calculations must account for birthdays, leap years and boundary cases.

### Rule 2 – Request supported APIs and identify the software version

Always specify the language, framework and library versions. Ask AI to use documented APIs rather than inventing methods.

Pair 2 demonstrated the risk of accepting an unsupported DataFrame method without checking the actual library documentation.

### Rule 3 – State timezone and environment assumptions explicitly

Never leave important environment settings implicit.

Pair 3 demonstrated why appointment timestamps must explicitly identify the clinic timezone instead of depending on the server's local timezone.

### Rule 4 – Remove patient information and credentials before prompting

Never include real patient identifiers, medical reports, test results, passwords, API keys or cloud credentials in an unapproved AI prompt.

Pair 4 demonstrated that technical troubleshooting can be performed using synthetic information and sanitized configuration.

### Rule 5 – Demand independent tests and verify the results

Ask AI to provide test cases, explain expected outputs and identify limitations. Execute the code and compare the results with official documentation.

Pair 5 demonstrated why a claim about stable identifiers must be checked across separate processes rather than accepted from a single successful execution.

### Overall lesson

AI-generated code is a starting point, not proof of correctness. Developers working on health software must protect patient information, understand the generated implementation and independently verify important behaviour before relying on it.
