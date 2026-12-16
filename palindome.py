'''sdef isPalindrome(x):
    return str(x) == str(x)[::-1]

print(isPalindrome())   # True
print(isPalindrome(123))   # False


"""
num = int(input("Enter the number:"))
add = 0

while num > 0:
    digit = num%10     # add = add+digit
    num //= 10

    add += digit

print(add)
'''
# Reverce of a Number


num = int(input("Enter a number: "))

a = 0

while num > 0:
    digit = num % 10
    a = a * 10 + digit
    num = num // 10

print( a)





