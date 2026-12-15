fruits={'mango','apple','strawberry','oranges','Banana'}
print(fruits)
print(type(fruits))
print("oranges" in fruits)

            ##set Metods
#to add items in a set we use .add() it adds one item
fruits.add('lemon')
print(fruits)

#to update items in the set we use update() adds multiple items

fruits.update(['chery','grapes'])
print(fruits)

#to remove item we use remove()
fruits.remove('apple')
print(fruits)

#we use .discard() to remove items
fruits.discard('lemon')
print(fruits)

#to remove every thing from the set we use .clear()
fruits.clear()
print(fruits)

#A set is a data structure that is used to hold only unique values. Values in a set are not usually stored in their original order, therefore use set to store values you do not have to access their index.

days = {"monday","tuesday","wednesday","thursday", "friday","saturday","sunday","sunday","sunday","sunday"}
print(days)

#Remove friday and sunday from the set using methods.
days.remove('friday')
days.discard('sunday')
print(days)
#Add them back to the set
days.update(['friday','sunday'])
print(days)
