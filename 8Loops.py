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


