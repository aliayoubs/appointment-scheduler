class AppointmentScheduler:

    def __init__(self, appointments):
        self.appointments = appointments

    def find_appointment(self, appointment_id):
        return self.appointments.get(appointment_id)

    def is_slot_available(self, day, slot, appointment_id):
        for current_id, appointment in self.appointments.items():
            if current_id != appointment_id:
                if appointment["day"] == day and appointment["slot"] == slot:
                    return False

        return True

    def move_appointment(self, appointment_id, new_day, new_slot):
        appointment = self.find_appointment(appointment_id)

        if appointment is None:
            print("Appointment ID not found.")
            return

        if not isinstance(new_slot, int) or new_slot < 1 or new_slot > 8:
            print("Invalid slot number.")
            return

        if not self.is_slot_available(new_day, new_slot, appointment_id):
            print("Destination slot is already booked.")
            return

        appointment["day"] = new_day
        appointment["slot"] = new_slot

        print("Appointment moved successfully.")

    def display_appointments(self):
        for appointment_id, appointment in self.appointments.items():
            print(
                "ID:", appointment_id,
                "| Day:", appointment["day"],
                "| Slot:", appointment["slot"]
            )


def main():
    appointments = {
        "101": {"day": "Monday", "slot": 2},
        "102": {"day": "Monday", "slot": 4},
        "103": {"day": "Tuesday", "slot": 3}
    }

    scheduler = AppointmentScheduler(appointments)

    print("Current Appointments:")
    scheduler.display_appointments()

    appointment_id = input("\nEnter appointment ID: ")
    new_day = input("Enter new day: ").capitalize()
    slot_input = input("Enter new slot (1-8): ")

    if not slot_input.isdigit():
        print("Invalid slot number.")
        return

    new_slot = int(slot_input)

    scheduler.move_appointment(appointment_id, new_day, new_slot)

    print("\nUpdated Appointments:")
    scheduler.display_appointments()


if __name__ == "__main__":
    main()

def move_appointment(scheduler, appointment_id, new_day, new_slot):
    scheduler.move_appointment(appointment_id, new_day, new_slot)
