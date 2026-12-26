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




