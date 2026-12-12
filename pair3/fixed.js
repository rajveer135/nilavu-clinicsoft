
function calculateReminder(date, time) {
  const [year, month, day] = date.split("-").map(Number);
  const [hours, minutes] = time.split(":").map(Number);

  // Convert clinic IST time to UTC
  const appointmentTime = new Date(
    Date.UTC(year, month - 1, day, hours - 5, minutes - 30)
  );

  const reminderTime = new Date(
    appointmentTime.getTime() - 2 * 60 * 60 * 1000
  );

  return {
    appointment: appointmentTime.toISOString(),
    reminder: reminderTime.toISOString()
  };
}

const appointments = [
  { date: "2026-11-13", time: "09:30" },
  { date: "2026-11-14", time: "09:30" },
  { date: "2026-11-15", time: "09:30" }
];

for (const appt of appointments) {
  const result = calculateReminder(appt.date, appt.time);

  console.log("Clinic appointment:", appt.date, appt.time, "IST");
  console.log("Appointment UTC:", result.appointment);
  console.log("Reminder UTC:", result.reminder);
  console.log("-------------------------");
}
