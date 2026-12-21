def odd_or_even(num):
    if num % 2 ==0:
        print("Even number", num)
    else:
        print("Odd number", num)

num = int(input("Enter the number you wana check:"))
odd_or_even(num)


def calculator(choice,num1 , num2):
    if choice ==1:
        print("Addition ")
        sum = num1+num2
        print(sum)

    elif choice == 2:
        print("Substration")
        subs = num1-num2
        print(subs)

    elif choice == 3:
        print("Multiplication")
        multiplication = num1 * num2
        print(multiplication)

    elif choice == 4:
        print("Division")
        divition = num1/num2
        print(divition)
    
    else:
        print("Invalid choice")
        
choice = int(input("Enter the choice:"))
num1 = int(input("Enter the first number:"))
num2= int(input("Enter the second number:"))

calculator(choice, num1, num2)



def largest_of_three_number(num1, num2, num3):
    if num1 > num2 and num1 > num3:
        print("Greater number first", num1)
    elif num2 > num1 and num2 > num3:
        print('Greatest number second', num2)
    else:
        print("Greatest number three", num3)

num1= int(input("Enter the first number"))
num2= int(input("Enter the second number"))
num3= int(input("Enter the Third number"))

largest_of_three_number(num1, num2, num3)