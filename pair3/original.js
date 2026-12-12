
const appt = {
  date: "2026-11-14",
  time: "09:30"
};

// Original implementation
const appointmentTime = new Date(
  `${appt.date}T${appt.time}`
);

const reminderTime = new Date(
  appointmentTime.getTime() - 2 * 60 * 60 * 1000
);

console.log("Appointment:", appointmentTime.toISOString());
console.log("SMS reminder:", reminderTime.toISOString());
