class Appointment:
    def __init__(self, appointment_id, client_name, day, slot_number):
        if slot_number < 1 or slot_number > 8:
            print("Invalid slot number")
            return

        # store appointment details
        self.appointment_id = appointment_id
        self.client_name = client_name
        self.day = day
        self.slot_number = slot_number
        


class Scheduler:
    def __init__(self):
        self.appointments = []

    def add_appointment(self, appointment):
        # use the booking method
        self.book_appointment(appointment)

    def search_appointment(self, appointment_id):
        # search for an appointment by id
        for appointment in self.appointments:
            if appointment.appointment_id == appointment_id:
                return appointment

        return None

    def is_slot_available(self, day, slot_number, excluded_appointment=None):
        for existing in self.appointments:
            if existing is not excluded_appointment:
                if existing.day == day and existing.slot_number == slot_number:
                    return False

        return True

    def book_appointment(self, appointment):
        # check if the requested slot is occupied
        if not hasattr(appointment, "slot_number"):
            return

        if self.search_appointment(appointment.appointment_id) is not None:
            print("Appointment ID already exists")
            return

        if not self.is_slot_available(appointment.day, appointment.slot_number):
            print("Slot is already occupied")
            return

        self.appointments.append(appointment)
        print("Appointment booked successfully")

    def cancel_appointment(self, appointment_id):
        # cancel appointment using its id
        for appointment in self.appointments:
            if appointment.appointment_id == appointment_id:
                self.appointments.remove(appointment)
                print("Appointment cancelled successfully")
                return

        print("Appointment not found")

    def display_schedule(self, day):
        longest_run = 0
        current_run = 0

        print("\nSchedule for", day)

        for slot in range(1, 9):
            if not self.is_slot_available(day, slot):
                print("Slot", slot, ": Booked")
                current_run = 0
            else:
                print("Slot", slot, ": Free")
                current_run += 1

                if current_run > longest_run:
                    longest_run = current_run

        print("\nLongest consecutive free slots:", longest_run)

    def move_appointment(self, appointment_id, new_day, new_slot):
        appointment = self.search_appointment(appointment_id)

        if appointment is None:
            print("Appointment ID not found.")
            return

        if not isinstance(new_slot, int) or new_slot < 1 or new_slot > 8:
            print("Invalid slot number.")
            return

        if not self.is_slot_available(new_day, new_slot, appointment):
            print("Destination slot is already booked.")
            return

        appointment.day = new_day
        appointment.slot_number = new_slot

        print("Appointment moved successfully.")

    def display_appointments(self):
        if len(self.appointments) == 0:
            print("No appointments found.")
            return
#
        for appointment in self.appointments:
            print(
                "ID:", appointment.appointment_id,
                "| Client:", appointment.client_name,
                "| Day:", appointment.day,
                "| Slot:", appointment.slot_number
            )
