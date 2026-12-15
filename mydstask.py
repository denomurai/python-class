my_ds = [23, 'Jane', (560), ["Lesson", "Maths", {"currency" : "KES"}], 987, (76,"John")]
print(my_ds)
print(type(my_ds))
#1. Print KES
print(my_ds[3][2]['currency'])
# 2. Print 560
print(my_ds[2])
# 3. Print Maths
print(my_ds[3][1])
# 4. In the dictionary with the key currency, add another key “amount” with value 90
my_ds[3][2]['amount']=90
print(my_ds)
# 5. Reverse 987 to 789 without using an inbuilt -method or Assigning 789 manually.
#      Hint: Strings can be reversed using [::]
x=my_ds[4]
print(x)
x=str(x)
print(type(x))
x=x[::-1]
x=int(x)
print(x)

# 6. Change the name “John” to “Jane” .
y=my_ds[5]
y=list(y)
print(type(y))
y[1]='Jane'
print(y)
y=tuple(y)
my_ds.pop(5)
print(my_ds)
my_ds.append(y)
print(my_ds)
