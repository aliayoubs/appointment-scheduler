class AppointmentScheduler:
    def __init__(self, appointments):
        self.appointments = appointments

    def display_schedule(self, day):
        booked_slots = self.appointments[day]
        longest_run = 0
        current_run = 0

        print("\nSchedule for", day)

        for slot in range(1, 9):
            if slot in booked_slots:
                print("Slot", slot, ": Booked")
                current_run = 0
            else:
                print("Slot", slot, ": Free")
                current_run += 1

                if current_run > longest_run:
                    longest_run = current_run

        print("\nLongest consecutive free slots:", longest_run)


def main():
    appointments = {
        "Monday": [1, 5, 6, 8],
        "Tuesday": [1, 2, 3, 4, 5, 6, 7, 8],
        "Wednesday": [],
        "Thursday": [2, 3, 4],
        "Friday": [1, 3, 5, 7]
    }

    scheduler = AppointmentScheduler(appointments)

    day = input("Enter a day: ").capitalize()

    if day in appointments:
        scheduler.display_schedule(day)
    else:
        print("Invalid day.")


if __name__ == "__main__":
    main()

def display_daily_schedule(scheduler, day):
    scheduler.display_schedule(day)
