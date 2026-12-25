#Logical 'And' , Bitwise '&'

# Bitwsie & converts the vlaue of int into bits then compare it whereas logical operator compare with decimal only


#And Operation - All of them are must br True for True
print(123 > 54 and 45 == 45)

print(32 > 30 and 90 == 90 and 89 < 98)


#Or Operation - At least one of them must be True for True
print(12 != 12 or 34 == 87 or 8778> 9)

print(54 != 54 or 87<7 or 65 > 100)

print(56 != 56 or 87 > 67 or 87 < 68 or 90 == 90 or 78 != 8)


#Not operation - Revert True into False and False into True

print(not 12 == 12)

print(not 24 != 24 )


#Mental Exercise 

print((76 == 89) != (6>3))

print((87 == 87) != (98 > 3))

print(12 < 10 or 45 == 56 or 69 > 70 or 15!= 13)



print(True and bool(0))
# 0 is falsy value 