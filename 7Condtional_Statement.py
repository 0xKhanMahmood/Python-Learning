xyz = 13

if xyz > 10:
    print("the no is greater than xyz")





age = int(input("Enter your Age:"))

if age >= 18:
    print("Eligible for Vote")
else:
    print("Not Eligile for vote")





a = input("Enter your no.")

a = 12
if a > 10:
    print("I will do my task A")
else:
    print("I will do my task B")







money = int(input("The money I got from mummy: "))
if money == 10:
    print("I will get the choco bar icecream")
elif money == 20:
    print("I will get cold drink")
elif 0 < money < 10:
    print("I will return money to the mummy")
elif money <= 0:
    print("Invalid input")
else:
    print("I will get Mango bar Ice Cream")





""" MENATAL EXERCISE"""

# Q. Accept the two number and print the grreatest between them

number1 = int(input("Enter the number1: "))
number2 = int(input("Enter the number2: "))

if number1 > number2:
    print("number1 is greater than number2")
else:
    print("number2 is greater than number1")






# Q. Accept the gender fromm the user as char and print the respective greeting message
# Ex "good Morning Sir or Mam, based on the gener"

Greeting = input("Enter the gender: ").lower()

if Greeting == "male":
        print("Good Morning Sir")
else:
        print("Good Morning mam")





# Accept an intergar and check whether it is even or odd

Number = int(input("Enter your no: "))

if Number % 2 == 0:
    print("The number is even")
else:
    print("The number is odd")



# Q.- Accept a year and check if it is a leap year or not

year = int(input("Enter the year: "))

if year % 400 == 0:
    print(year,"is a leap year")
elif year % 100 == 0:
    print(year, "is not leap year")
elif year % 4 == 0:
    print(year,"is a leap year")
else:
    print(year,"is not a leap year")


""" 
Leap year conditions
Condition 1: If a year is divisible by 400, it is a leap year.

Example: 2000

Condition 2: If a year is divisible by 4 BUT NOT divisible by 100, it is a leap year.

Example: 2020

Otherwise: It is not a leap year.
"""


#Alternate code

yrs = int(input("Enter your age: "))

if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print(f"{yrs} is a leap year")
else:
    print(f"{yrs} is not leap year")



t = int(input(f"Enter the temperature: "))

if t < 0:
    print("Freezing cold❄️")
elif 0 <= t < 10:
    print("Very Cold🥶")
elif 10 <= t < 20:
    print("cold🧣🧤🧥")
elif 20 <= t < 30:
    print("Pleasant⛅")
elif 30 <= t < 40:
    print("Hot🔥")
else:
    print("Very Hot🌋")