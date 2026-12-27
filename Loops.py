
# While loop is used to execute a block of code repeatedly as long as a given condition is true. The syntax of a while loop is as follows:

num = int(input("Enter a number: "))
i = 1
while i <= 10:
    print(num *i)
    i += 1  

# For loop is used to iterate over a sequence (such as a list, tuple, string, etc.) or other iterable objects. The syntax of a for loop is as follows:


num = int(input("Enter the number:"))
for i in range(1, 11):
    print(num * i)



a = [1, 2, 3, 4, 5]
for i in a:
    print(i)



for i in range(1, 11):
    if i % 2 == 0:
        continue
    print(i)


for i in range(1, 10):
    if i == 5:
        break   
    print(i)


for i in range(1, 10):
    if i == 5:
        pass
    print(i)




