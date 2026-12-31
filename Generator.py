'''itterabl = [1,2,3]

iteration - Action 

iterator - using which yield '''




'''1. Iterable

An iterable is an object that can be traversed (looped through) one element at a time.
which can be used in loop again again 
Examples:

List
Tuple
String
Set
Dictionary
Range
numbers = [10, 20, 30]

for num in numbers:
    print(num)

Here, numbers is an iterable.

Definition

Iterable: An object that can be looped through using a for loop'''





''''
2. Iteration

Iteration is the process of accessing elements one by one from an iterable.
by triversing through that collection 

name = "Python"

for ch in name:
    # print(ch  '''



'''
3. Iterator

An iterator is an object that actually fetches the next value during iteration.
used to perform manual itteration over the itteratble 

We create an iterator using iter().

numbers = [10, 20, 30]

it = iter(numbers)

print(next(it))
print(next(it))
print(next(it))  '''



a = 'Hello'
b = iter(a)
print(type(b))
print(b)



a = (1,2,3)   # not valid for single value data like 23, 45, 89
              #[ 1]  (1,) it is ok
b = iter(a)
print(type(b))
print(b)



# itter is an inbuild function that converts itterable into itterator

#varible = iter(collection)
#the variable means iterable

a = "Hello"
b= iter(a)
print(next(b))
print(next(b))
print(next(b)) 
print(next(b))
print(next(b))

# using foor loop

numbers = [1, 2, 3, 4]
b = iter(numbers)
for num in b:
    print(num)



# using type casting

a = [1,2,3,4,5,6]
b = iter(a)
print(tuple(b))
print(list(b))
print(set(b))


#A generator is a special type of function that returns values one at a time instead of returning all values at once.

#It uses the yield keyword instead of return.
#save memory and work with large data effeciently
# it remembers the previous execution


def numbers():
    return [1, 2, 3]

print(numbers())






def numbers():
    yield 1
    yield 2
    yield 3

g = numbers()

print(next(g))
print(next(g))
print(next(g))



