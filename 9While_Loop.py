"""A while loop is used to execute a block of code repeatedly as long as a condition is True.

While Loop is used to execute a block of statements repeatedly until a given condition is satisfied.
When the condition becomes false, the line immediately after the loop in the program is executed.

"""

# #infinite time prints

# infi = 1

# while infi <= 30:
#     print("Hello man  I am human CC 9878 kbsjcv" )


# # Print somehting X time

# a = 0
# while a <= 15:
#     print(a)
#     a += 3




# # Q. Separate each digit of a number and print it on the new line

# a = int(input("Enter your no. "))

# while a > 0:
#     print(a % 10)
#     a = a // 10

#     # break


# # Q. Accept a number and print its reverse

# a = int(input("Enter your number: "))

# rev = 0
# while a > 0:
#     rev = (rev * 10 + a % 10)
#     a = a // 10
# print(rev)



# # Q. Accept a number and check if it is a pallindromic number (If number and its reverse are equal?

# a = int(input("Enter your number: "))
# Copy = a

# rev = 0
# while a > 0:
#     rev = (rev * 10 + a % 10)
#     a = a // 10


# if Copy == rev:
#     print(f"{Copy} is a Palindrome number")
# else:
#     print(f"{Copy} is not a Palindrome number")



# Create a random number guessing game with python.

import random

myNum = int(input("Enter your number: "))
num = random.randint(1, 10)

if myNum == num:
    print(f"My number is {myNum} and computer chooses {num} So\nI won")
else:
    print(f"My number is {myNum} and computer chooses {num} So\nI Loss")


