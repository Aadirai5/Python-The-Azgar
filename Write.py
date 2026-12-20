'''file = open("data.txt", "w")
file.write("Hello Aadi")
file.close()
'''

with open("data.txt", "w") as A:
    A.write("Aadi rai\n")
    A.write("Anu \n")
    


with open("anu.txt", "w") as A:
    A.writelines(["aadi", "\nRiya", "Anu"])
    
    
