
# simple if statement

num = int(input("Enter a number: "))
if num > 0:
    print("The number is positive.")




# if-else statement


num = int(input("Enter a number: "))
if num > 0:
    print("The number is positive.")
else:
    print("The number is not positive.")




# if-elif-else statement

num = int(input("Enter a number: "))
if num > 0:
    if num % 2 == 0:
        print("The number is positive and even.")   
    else:
        print("The number is positive and odd.")    
else:
    print("The number is not positive.")




# nested if elif statement

marks = int(input("Enter a number: "))
if marks > 0: 
    if marks >= 90:
        print("Grade: A")
    elif marks >= 80:
        print("Grade: B")
    elif marks >= 70:
        print("Grade: C")
    elif marks >= 60:
        print("Grade: D")
    else:
        print("Grade: F")
    

