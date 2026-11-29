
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

    def book_appointment(self, appointment):
        # check if the requested slot is occupied
        for existing in self.appointments:
            if existing.day == appointment.day and existing.slot_number == appointment.slot_number:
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
