items = [ "apple", "banana", "cherry", "date", "elderberry" , 10, 50, 9.08, "Aadi rai" ]
print(items)  # Output: ['apple', 'banana', 'cherry', 'date', 'elderberry', 10, 50, 9.08, 'Aadi rai']
print(type(items))  # Output: <class 'list'>    
print(len(items))  # Output: 9
print(items[0])  # Output: apple indexing
print(items[-1])  # Output: Aadi rai negative indexing
print(items[2:5])  # Output: ['cherry', 'date', 'elderberry'] slicing


items.append("fig")  # Adding an item to the end of the list 
print(items)  # Output: ['apple', 'banana', 'cherry', 'date', 'elderberry', 10, 50, 9.08, 'Aadi rai', 'fig']
items.insert(2, "grape")  # Inserting an item at a specific ind0ex
print(items)  # Output: ['apple', 'banana', 'grape', 'cherry', 'date', 'elderberry', 10, 50, 9.08, 'Aadi rai', 'fig']
items.remove("banana")  # Removing an item by value 
print(items)  # Output: ['apple', 'grape', 'cherry', 'date', 'elderberry', 10, 50, 9.08, 'Aadi rai', 'fig']
items.pop(3)  # Removing an item by index
print(items)  # Output: ['apple', 'grape', 'cherry', '
