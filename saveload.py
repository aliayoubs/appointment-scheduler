
from appointment_search import Appointment


def save_appointments(scheduler):
    with open("appointments.txt", "w") as file:
        for appointment in scheduler.appointments:
            line = (
                str(appointment.appointment_id) + ","
                + appointment.client_name + ","
                + appointment.day + ","
                + str(appointment.slot_number) + "\n"
            )
            file.write(line)

    print("Appointments saved successfully.")


def load_appointments(scheduler):
    try:
        new_appointments = []

        with open("appointments.txt", "r") as file:
            for line in file:
                line = line.strip()
                details = line.split(",")

                appointment_id = details[0]
                client_name = details[1]
                day = details[2]
                slot_number = int(details[3])

                appointment = Appointment(
                    appointment_id,
                    client_name,
                    day,
                    slot_number
                )

                if not hasattr(appointment, "slot_number"):
                    print("Invalid appointment data.")
                    return

                new_appointments.append(appointment)

        scheduler.appointments = new_appointments
        print("Appointments loaded successfully.")

    except FileNotFoundError:
        print("No saved appointments found.")

