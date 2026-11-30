from appointment_search import Appointment, Scheduler
from Daily_schedule import display_daily_schedule
from Move_appointment import move_appointment
from saveload import save_appointments, load_appointments


def main():
    scheduler = Scheduler()

    while True:
        print("\n===== APPOINTMENT SCHEDULER =====")
        print("1. Add Appointment")
        print("2. Search Appointment")
        print("3. Display Daily Schedule")
        print("4. Move Appointment")
        print("5. Cancel Appointment")
        print("6. Display All Appointments")
        print("7. Save Appointments")
        print("8. Load Appointments")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            appointment_id = input("Enter appointment ID: ")
            client_name = input("Enter client name: ")
            day = input("Enter day: ").capitalize()
            slot_input = input("Enter slot number (1-8): ")

            if not slot_input.isdigit():
                print("Invalid slot number.")
                continue

            slot_number = int(slot_input)

            if slot_number < 1 or slot_number > 8:
                print("Invalid slot number.")
                continue

            appointment = Appointment(
                appointment_id, client_name, day, slot_number
            )

            scheduler.add_appointment(appointment)

        elif choice == "2":
            appointment_id = input("Enter appointment ID: ")
            appointment = scheduler.search_appointment(appointment_id)

            if appointment is None:
                print("Appointment not found.")
            else:
                print("Appointment found:")
                print("ID:", appointment.appointment_id)
                print("Client:", appointment.client_name)
                print("Day:", appointment.day)
                print("Slot:", appointment.slot_number)

        elif choice == "3":
            day = input("Enter day: ").capitalize()
            display_daily_schedule(scheduler, day)

        elif choice == "4":
            appointment_id = input("Enter appointment ID: ")
            new_day = input("Enter new day: ").capitalize()
            slot_input = input("Enter new slot (1-8): ")

            if not slot_input.isdigit():
                print("Invalid slot number.")
                continue

            new_slot = int(slot_input)
            move_appointment(
                scheduler, appointment_id, new_day, new_slot
            )

        elif choice == "5":
            appointment_id = input("Enter appointment ID: ")
            scheduler.cancel_appointment(appointment_id)

        elif choice == "6":
            scheduler.display_appointments()

        elif choice == "7":
            save_appointments(scheduler)

        elif choice == "8":
            load_appointments(scheduler)

        elif choice == "9":
            print("Thank you for using the Appointment Scheduler!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
