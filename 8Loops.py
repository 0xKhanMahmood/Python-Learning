#Range function

a = range(1,20,1) #it print till 19 only, prints 1 word/chracter less than given value by us

for i in a:
    print(i)


for i in range(1,41,5):
    print(i)


for i in range(10):
    print(i)



#Reverse range
for i in range(16,0,-1):
    print(i)



for i in range(-8,-15,-1):
    print(i)


#Print Table
for i in range(5,51,5):
    print(i)


n = int(input("Enter your table: "))
for i in range(n,(n*10)+1,n):
    print(i)



#Loops in Strings
#Using index values

a = "MOUNTAIN"

for i in range(0,8,1):
    print(a[i])





x = "Quantum Computing is future"
print(len(x))

for i in range(len(x)):
    print(x[i])




#Iterating directly over the string we don't use the range function

y = "I am a human being"

for i in y:
    print(i)


z = "I am invetible"
for char in z:
    print(char)




#Break, Continue and Pass

for i in range(1, 21):
    if i == 15:
        break
    else:
        print(i)



for i in range(20, 30):
    if i == 25:
        continue
    print(i)


for i in range(5):
    if i == 3:
        pass  # Placeholder for future code
    print(i)



#for-else statement 
for i in range(1, 15):
    if i == 10:
        print("Break statement is executed")
        break
    print(i)

else:
    print("Break statment is not executed")



#Another one with non execution of for statement 

for i in range(100, 1000, 100):
    if i == 10:
        print("Break statement is executed")
        break
    print(i)

else:
    print("Break statment is not executed")




# Question: Accept an integer and Print hello world n times

Z = int(input("Enter your number: "))
for i in range(Z):
    print("Hello World")


# Question: Print natural number up to n
n = int(input("Enter your no.: "))
for i in range(1, n+1):
    print(i)


# Q.: Reverse for loop. Print n to 1
n = int(input("Enter your number: "))
for i in range(n, 0, -1):
    print(i)


# Q. Take a number as input and print its table
X = int(input("Enter table of number you want  : "))
for i in range(X, X*11, X):
    print(i)


# Q. Find the Sum up to n terms
n = int(input("Enter your nth term: "))
sum = 0
for i in range(1, n+1):
    sum = sum + i
#i act as compounding for ex. i = 1 2 3 4, then it will uses each value to add in sum var. one by one
    
print(f"the sum of nth tern is {sum}")



#Q. Factorial of a number
# n = n x (n-1) x (n-2) x (n-3) x (n-4).....1
# for ex.-  5! = 5 x 4 x 3 x 2 x 1

n = int(input("Enter your the no. for factorial: "))
factorial = 1
for i in range(n, 0, -1):
    factorial = factorial * i

print(f"the factorial is {factorial}")




#Q.  Print the sum of all even & odd numbers in a range separately

n = int(input("Enter the range for sum of even: "))

EvenSum = 0
for i in range (2, n+1, 2):
    print(i)  #it is using to check the even numbers
    EvenSum = EvenSum + i

print("The of even value is",EvenSum)




#Odd Sum
n = int(input("Enter the range for sum of Odd no.: "))

OddSum = 0
for i in range(1, n+1, 2):
    print(i)
    OddSum = OddSum + i
print(f"The sum of the odd value is {OddSum}")



