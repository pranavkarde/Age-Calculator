# Write a program for Calculating Age by importing .

from datetime import date
import calendar
while (True):
    try:
        day = int(input("Enter your birth day: "))
        month = int(input("Enter your birth month: "))
        year = int(input("Enter your birth year: "))

        today = date.today()

        years = today.year - year
        months = today.month - month
        days = today.day - day
    except ValueError:
        print("Don't Enter Str and Symbols---Try Again")
    else:    
        if days < 0:
            months -= 1
            if today.month == 1:
                prev_month = 12
                prev_year = today.year - 1
            else:
                prev_month = today.month - 1
                prev_year = today.year

            days_in_prev_month = calendar.monthrange(prev_year, prev_month)[1]
            days += days_in_prev_month

        if months < 0:
            years -= 1
            months += 12

        if (year, month, day) > (today.year, today.month, today.day):
            print("Birth date can't be in the future!")
        else:
            print(f"Your age is: {years} years, {months} months, {days} days")
        break
