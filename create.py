#File Handling in Python
#File Handling is the process of creating, opening, reading, writing, appending, and closing files in Python.
#It allows us to store data permanently in a file instead of keeping it only in memory.

# it is a contener in a computer system that stores data inforamtion permanentily.
#Handlimg is process of maneging and controling the operstion on a file safely.
#file handeling it is a process of performing crud read write  operation on the file safely efficenty using python codes
# operation involed in file handiling 

# opening file reading writeing closing
# 1 readable file and non readable file
# open function it is a inbuild function used for acces file..
# it is a inbuild functon used to get accesibiliy of the file on which operation get performed

A = open("Aadi", "x")
A.close()


a = open("file_path", "Modes")
a.close()

'''Common Modes

Mode	Description
"r"	    Read file (default)
"w"	    Write file (creates new file or overwrites existing file)
"a"	    Append data to file
"x"	    Create a new file
"r+"	Read and write
"w+"	Write and read
"a+"	Append and read'


# with content maneger

with open ("file_path", "Mode") as file_obj:
    # logic of code
    '''

# write mode is used to wite data inside the file 
# if  file is not created it will create the file by itself and wite if file is alredy create it jusg
# write into it
# for that we will make use of write funtion and write lines function