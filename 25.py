# Write a program to display current date and time using datetime module.

import datetime

now = datetime.datetime.now()

print("Current date and time:", now)
print("Date:", now.date())
print("Time:", now.time())
print("Year:", now.year)
print("Month:", now.month)
print("Day:", now.day)
print("Formatted:", now.strftime("%d-%m-%Y %H:%M:%S"))
