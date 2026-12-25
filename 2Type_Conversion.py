a = 12

a = str(a) #we used str func. to convert the int value to str

print(a)
print("the type of a is now", type(a))




b = "12"

print(type(b))

b = int(b)
print("the type of b is now", type(b))


#Also lets put a into c with type conversion feature
c = str(a)
print("the type of c is now", type(c))


#Just testing print strings with quote symbol
x = " '12' "

print(x)

y = ' "50" '
print(y)




#Binary String Conversion

s = "10010"
a = int(s, 2)
print(type(a))
print(a)


b = float(s)
print(type(b))
print(b)





#Bool() coversion 

"""
In bool everything converts into True whether string, number etc.
Except 7 Falsy Value which are:-
False --> False value itself
0  --> the number 0
0.0 --> the number 0.0
" " --> empty string
[] --> List
() --> Tuple
{} --> Dictionary


"""

a = False
print(type(a))

x = bool(a)
print(x)




b = 34789

y = bool(b)
print(y)




c = ""
z = bool(c)

print(z)



m = 0.0
n = bool(m)

print(m)
print(type(m))

print(n)
print(type(n))