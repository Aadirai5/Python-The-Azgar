for row in range(1, 6):
    for column in range(1, row + 1):
        print(column, end="")
    print()







for row in range(1, 6):
    for column in range(1, row + 1):
        print( "*" ,end="")
    print()






for row in range(4):
    for column in range(4):
        print(1, end="")
    print()   





for row in range(5):
    for column in range(5):
        print("*", end="")
    print()





for row in range(1, 6):
    print("*" * row)

for row in range(4, 0, -1):
    print("*" * row)





rows = 4

for i in range(1, rows + 1):

    # Print spaces
    for j in range(rows - i):
        print(" ", end="")

    # Print stars
    for k in range(2 * i - 1):
        print("*", end="")

    print() 





row  = 10

for i in range(1,row+1):
    for j in range(row -i):
        print(" " , end="")

    for k in range(2*i-1):
        print("*", end="")

    print()





row = 20

for i in range(1, row+1):
    for j in range(row - i):
        print(" ", end="")
    for k in range(2*i-1):
        print("*", end="")
    print()





rows = 4

for i in range(1, rows + 1):
    print(" " * (rows - i) + "*" * (2 * i - 1))


for i in range(rows - 1, 0, -1):
    print(" " * (rows - i) + "*" * (2 * i - 1))




row = 5
for i in range(1, row+1):
    print(" " * (row-i) + "*" * (2*i-1))

for j in range(row-1, 0 , -1):
    print(" " *(row-i)+ "*" * (2*i-1))






row = 5
for i in range(row-1, 0, -1):
    print(" " *(row-i) + "*" * (2*i-1))







letters = "ABCDE"

for i in range(1, 6):
    print(letters[:i])




num = "0,1,0,1,0,1"

for i in range(1,6):
    print(num[:i])




letters = "ABCDE"

for i in range(1, 6):
    print(letters[:-i])




letters = "ABCDE"

for i in range(6,0):
    print(letters[:i])
