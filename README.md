# appointment scheduler

## description
a simple python-based appointment scheduling system that allows users to manage client appointments through a menu-driven program.

## features
- add and book appointments
- search for appointments using their id
- prevent duplicate appointment ids
- prevent booking occupied slots
- cancel appointments
- move appointments to another day or time slot
- display daily schedules and available slots
- find the longest consecutive sequence of free slots
- save and load appointments using a text file

## project files
- main.py – connects all the features and runs the program
- appointment_search.py – handles appointments, booking, searching, and cancellation
- daily_schedule.py – displays daily schedules and free slots
- move_appointment.py – handles moving appointments
- saveload.py – saves and loads appointments from a text file

## how to run
1. make sure all python files are in the same folder.
2. run main.py.
3. follow the menu instructions to manage appointments.

## requirements
- python 3

## data storage
appointments are saved in appointments.txt and can be loaded again when the program is restarted.
