# The dictinory of the data is always the same, so we can put it in a separate file for better organization.
# The dictionary is a mapping from the column names to the data types of the columns.      

student_data = {
    'name': 'Aadi',
    'age': 25,
    'grade': 'A',  
    'subjects': ['Math', 'Science', 'English'],
    'is_enrolled': True
    }
print(student_data)
print(student_data)  # Output: {'name': 'Aadi', 'age': 25, 'grade': 'A', 'subjects': ['Math', 'Science', 'English'], 'is_enrolled': True}
print(type(student_data))  # Output: <class 'dict'> 
print(student_data['name'])  # Output: Aadi indexing
print(student_data['subjects'])  # Output: ['Math', 'Science', 'English']       
student_data['age'] = 26  # Updating the value of an existing key
print(student_data)  # Output: {'name': 'Aadi', 'age': 26, 'grade': 'A', 'subjects': ['Math', 'Science', 'English'], 'is_enrolled': True}
student_data['city'] = 'Delhi'  # Adding a new key-value pair   
print(student_data)  # Output: {'name': 'Aadi', 'age': 26, 'grade': 'A', 'subjects': ['Math', 'Science', 'English'], 'is_enrolled': True, 'city': 'Delhi'}
del student_data['grade']  # Deleting a key-value pair      
print(student_data)  # Output: {'name': 'Aadi', 'age': 26, 'subjects': ['Math', 'Science', 'English'], 'is_enrolled': True, 'city': 'Delhi'}    
print(student_data.keys())  # Output: dict_keys(['name', 'age', 'subjects', 'is_enrolled', 'city'])
print(student_data.values())  # Output: dict_values(['Aadi', 26, [
