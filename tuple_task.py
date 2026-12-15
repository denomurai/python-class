numbers = (10, 20, 30, 40, 50)
# Add 60 to the end,Replace 30 with 35.
numbers=list(numbers)
numbers.append(66)
numbers[2]=35
numbers=tuple(numbers)
print(numbers)
values = (15, 5, 30, 25, 10) 
# arrange the elements in ascending order.
values=sorted(values)
print(values)
fruits = ("apple", "banana", "cherry", "banana", "mango", "banana")
# # Count occurrences of "banana",Remove all occurrences of "banana".
fruits_count=fruits.count('banana')
print(fruits_count)

names = ("Alice", "Bob", "Charlie", "David") 
names=sorted(names, reverse=True)
print(names)
# Reverse the order of elements using sort method.
colors = ("red", "blue", "green")
#add "yellow" at index 1,Extend with ["purple", "orange"]
