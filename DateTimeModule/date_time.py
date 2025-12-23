# The datetime module is one of the most important modules in Pyhton for handling dates and times.
# It allows you to create, maipulate, format, and perform operation with dates and times.


# The datetime module contains several classes:
# datetime.datetime - Represents both date and time
# datetime.date - Represents just the date (Year. month, day)
# datetime.time - Represents only time (hours, minutes, seconds etc)
# datetime.timedelta - Represents a duration, which is the difference between two dates or times.


####### datetime class from datetime module #######

# Working with Dates
from datetime import date

# Get today's date
today = date.today()
print(f"Today date is {today}")

# Accessing attributes of date - Year
print(f"Year from date object is {today.year}")

# Accessing attributes of date - Month
print(f"Month from date object is {today.month}")

# Accessing attributes of date - Date
print(f"Date from date object is {today.day}")

# Formatting Dates
# For formatiing the dates we use strftime method

formatted_date = today.strftime('%d/%m/%Y') # Day/Month/Year
print(f"Before formmating date value is {today} and after formatting date value is {formatted_date}")


# Common Format Codes for Dates

# Code          Meaning             Example
# %Y            Year (4 digits)     2023
# %m            Month (01 - 12)     10
# %d            Day (01 - 31)       07
# %A            Weekday (Full)      Saturday
# %B            Month (Full)        October


####### time class from datetime module #######

from datetime import time

# Creating a specific time
specific_time = time(10, 30, 45) # 10:30:45
print(f"A specific time is {specific_time}")

# Accessing time attributes

print(f"hour from specific time is {specific_time.hour}")
print(f"mintue from specific time is {specific_time.minute}")
print(f"seconds from specific time is {specific_time.second}")


####### datetime class from datetime module #######
from datetime import datetime
now = datetime.now()
print(f"Type of now is {type(now)}")
print(f"current time is {now}")

# Formatting datetime
# We can use strftime to format both date and time
formatted_datetime = now.strftime('%Y-%m-%d %H:%M:%S')
print(f"Formatted datetime is {formatted_datetime}")
print(f"Type of now is {type(formatted_datetime)}")

# Parsing Strings into datetime:strptime

date_string = "07-10-2023 14:23:55"
parsed_datetime = datetime.strptime(date_string, "%d-%m-%Y %H:%M:%S")
print(f"Parsed time type is {type(parsed_datetime)}")

# Working with Durations
from datetime import timedelta
delta = timedelta(days = 5)
print(f"Delta value is {delta}")

# Handling time zones
from datetime import timezone, timedelta

# UTC timezone
utc = timezone.utc
print(f"UTC time is {utc}")

####### Practical Examples ########

# Calculate age
birthday = date(1994, 1, 28)
age = today.year - birthday.year - ((today.month, today.day) < (birthday.day, birthday.day))
print(f"My age is {age}")