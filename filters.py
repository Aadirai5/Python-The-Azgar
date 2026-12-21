numbers = [1, 2, 3, 4, 5, 6]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

print(even_numbers)

# it is a built in python function use to select elements from a collection based on condition it 
# it keeps only thoes elementss for which the condition return true
#And removes the rest


number = [1,2,3,4,5]
result = []
for i in numbers:
    if i % 2==0:
        result.append(i)

print(result)
