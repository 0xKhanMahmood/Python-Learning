
name = "Akarsh"

age = "23"

print(name,age) 


name = "Khan Mahmood"
age = 99

print("Hello my name is",name,"& my age is",age)






#Formated String
x = 89
y = 769

print(f"the sum of x and y is {x+y}")

print(f"Hello my is {name} and my age is {age} years old")








#Raw String

"a raw string is a string in which python treats backslash (\) as normal chracters instead using them for special instructions"

print("Hello\nWorld")

print(r"Hello\nworld")

print(r"c:\new_folder\test.txt")




#Input

name = input("What is your name:")
print("Hello",name) 


age = input("Enter your age: ")
print(f"you are {age} years old")



num1 = input("Enter first number: ")
num2 = input("Enter first number: ")

print(num1 + num2)
#It will not add the number because input() function take as a string not int
#First we need to convert the string to integar

#input() --> Take input as string
#Let's add the number

numX = int(input("write the no. "))
numY = int(input("write the no. "))
numZ = int(input("write the no. "))


print(f"The sum of numX, numY and numZ is {numX+numY+numZ}")


#input("Hello what is your name") --> It stores the input value into grabage