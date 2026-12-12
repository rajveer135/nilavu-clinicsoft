
# Pair 3 - Appointment Reminder

## Problem
The original JavaScript implementation used the Date constructor
without specifying the clinic timezone.

The Docker container runs in UTC, whereas clinic appointment
times are stored in Indian Standard Time (IST).

## Root Cause
JavaScript interpreted the date-time string using the server's
local timezone instead of the clinic's timezone.

## Fix
The corrected implementation explicitly converts IST
(UTC+05:30) to UTC before subtracting two hours.

## Verification

Appointment: 2026-11-14 09:30 IST

Expected appointment UTC:
2026-11-14T04:00:00.000Z

Expected SMS reminder UTC:
2026-11-14T02:00:00.000Z

## Boundary Test
A 00:30 IST appointment correctly converts to:

Appointment: 2026-11-13T19:00:00.000Z
Reminder: 2026-11-13T17:00:00.000Z

## Security and Behaviour
No security controls were disabled.
The two-hour reminder interval was preserved.
The original appointment date and time inputs were preserved.

## Conclusion
The corrected implementation handles IST explicitly
and produces consistent UTC timestamps regardless of
the Docker container's local timezone.

The corrected implementation passed the recorded timezone
and midnight-boundary tests.

It prevents the Docker server's UTC timezone from changing
the intended clinic appointment time.

The reminder is calculated exactly two hours before
the appointment.

## Additional Verification: Three-Date Testing

The corrected implementation was tested using three appointment
dates: 13 November, 14 November and 15 November 2026.

The tests were executed under both server timezones:
- UTC
- Asia/Kolkata

All six appointment and reminder calculations produced
identical UTC timestamps under both environments.

### Test Results

| Date (IST) | Appointment UTC | Reminder UTC |
|---|---|---|
| 13 Nov 2026 | 04:00 | 02:00 |
| 14 Nov 2026 | 04:00 | 02:00 |
| 15 Nov 2026 | 04:00 | 02:00 |

### Conclusion

The corrected implementation explicitly handles the
clinic's IST timezone.

The tests confirm that server timezone settings do not
change the appointment or reminder timestamps.

The two-hour reminder interval is preserved.
