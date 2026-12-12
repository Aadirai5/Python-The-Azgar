text = "Aadi rai Delhi"
print(text)  # Output: Aadi rai Delhi
print(type(text))  # Output: <class 'str'>
print(len(text))  # Output: 16
print(text[0])  # Output: A indexing
print(text[-1])  # Output: i negative indexing
print(text[5:8])  # Output: rai slicing
print(text.upper())  # Output: AADI RAI DELHI  
print(text.lower())  # Output: aadi rai delhi
print(text.split())  # Output: ['Aadi', 'rai', 'Delhi'] 
print(text.strip())  # Output: Aadi rai Delhi
print(text.startswith("Aadi"))  # Output: True
print(text.endswith("Delhi"))  # Output: True
print(text.count("a"))  # Output: 2
print(text.isalpha())  # Output: False (because of spaces)
print(text.isdigit())  # Output: False
print(text.isalnum())  # Output: False (because of spaces)
print
print(text.replace("Delhi", "Mumbai"))  # Output: Aadi rai Mumbai
print(text.find("rai"))  # Output: 5    
