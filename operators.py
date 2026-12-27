# Arthmatic operators

a = 10
b = 3
print(a + b)  # addition
print(a - b)  # subtraction
print(a * b)  # multiplication  
print(a / b)  # division
print(a % b)  # modulus
print(a ** b)  # exponentiation
print(a // b)  # floor division


# comparison operators/ Relational operators

a = 10
b = 3
a == b  # equal to
a != b  # not equal to
a > b  # greater than
a < b  # less than
a >= b  # greater than or equal to
a <= b  # less than or equal to


# Assignment operators

a = 10
a += 5  # a = a + 5
a -= 5  # a = a - 5
a *= 5  # a = a * 5
a /= 5  # a = a / 5
a %= 5  # a = a % 5
a **= 5  # a = a ** 5
a //= 5  # a = a // 5

# Logical operators

a = 10 
b = 3

"""
And -/ If the both conditions are true then it will return true otherwise it will return false
Or -/ If at least one condition is true then it will return true otherwise it will return false
Not -/ If the condition is true then it will return false and if the condition is false then it will return true

"""

if a > 5 and b < 5:
    print("Both conditions are true")
if a > 5 or b < 2:
    print("At least one condition is true")
if not a > 5:
    print("Condition is false")



# Membership operator

"""
IN -/ if the value is present in the sequence then it will return true otherwise it will return false   
NOT IN -/ if the value is not present in the sequence then it will return true otherwise it will return false

"""

a = ( 10, 40, 10)

if 10 in a:
    print("10 is present in the tuple")
if 20 not in a:
    print("20 is not present in the tuple")


# Identity operators

"""
IS -/ if the both operands are same then it will return true otherwise it will return false
IS NOT -/ if the both operands are not same then it will return true otherwise it will return false

"""

a = (60 , 90)
b = (60 , 90)
if a is b:
    print("a and b are same")   
if a is not b:
    print("a and b are not same")