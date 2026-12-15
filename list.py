friuts=['Banana', 'Apple','Mango','Pineapple','Grapes']
print(type(friuts))
print(friuts)
#slicing
print(friuts[1:3])
print(friuts[2:5])

#updating item in list
friuts[2]='watermelon'
print(friuts)

#counting the number of items in list

print(len(friuts))

#in operator is used to check the membership of the item, it return Boolean
print ('Apple'in friuts)


#Append adds item at the end of the list
#insert add item at a specified index ie .insert(index, value)
number=[10,20,30,40,55,69]
number.append(77)
print(number)

number.insert(1,88)
print(number)

#remove removes the value
#pop removes item using index
number.remove(20)
print(number)

number.pop(3)
print(number)


my_list=["Alex","Mike",[10,20,["Apple","Mango",["Jane","Mary"]],30],True,False]

print(my_list[2][2][2][1])