# The datetime module is one of the most important modules in Pyhton for handling dates and times.
# It allows you to create, maipulate, format, and perform operation with dates and times.


# The datetime module contains several classes:
# datetime.datetime - Represents both date and time
# datetime.date - Represents just the date (Year. month, day)
# datetime.time - Represents only time (hours, minutes, seconds etc)
#datetime.timedelta - Represents a duration, which is the difference between two dates or times.

# Working with Dates
from datetime import date

# Get today's date
today = date.today()
print(f"Tdoay date is {today}")