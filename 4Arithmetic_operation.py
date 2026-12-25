a = 12
b = 12

print(a+b)
print(b-a)
print(a*b)


x = 20
y = 5

print(x/y)
#answer will be in the float which is 4.0, bcoz I wrote it in the form of p/q

print(x//y)
#Floor division only shows int value


m = 33
n = 10

print(m//n)
#Answer will be zero bcoz only int value will reflect

mn = m//n

print(type(mn))


print(10**3)
#10 has power of 3



j = 6
k = 2
print(j**k)



print(8**8)


"""
Traceback (most recent call last):
  File "d:\Coding Practice\Python\4Arithmetic_operation.py", line 41, in <module>
    print(11**10090)
    ~~~~~^^^^^^^^^^^
ValueError: Exceeds the limit (4300 digits) for integer string conversion; use sys.set_int_max_str_digits() to increase the limit


"""


#Modulus operations
print(34%3)



m_n = m%n

print(m_n)

print(a/b)


#Python BODMAS rule , It follows same rule as we have studied in the mathematics


result = 10 + 5 * (2 ** 3) - 6 / 2

print(result)
#Value will in the float too