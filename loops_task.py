# Write a program that displays a numbers 1 to 50 inside a list.
print("a program that displays a numbers 1 to 50 inside a list")
x = list(range(1,51))
lst=[]
for i in x:
    lst.append(i)
print(lst)
# From 1 above display the ones divisible by 7 or 5 inside a list.
print("\nFrom above display the ones divisible by 7 or 5 inside a list.")
lst1=[]
for y in x:
    if y%7==0 and y%5==0:
        lst1.append(y)
print(lst1)
# Find sum and average of values in the range between 10 to 40.
print("sum and average of values in the range between 10 to 40")
num1=list(range(10,41))
x=0
z=0
for i in num1:
    
    x=x+i
    z=z+1
y=x/z

print(f"sum is: {x} ")
print(f"Average is: {y}")
# Put in a list the first 10 odd numbers between 10 to 50. 
print("a list the first 10 odd numbers between 10 to 50\n")
odd_num = []
num1=list(range(10,51))
for i in num1:
    if i % 2 != 0:
        odd_num.append(i)
    if len(odd_num) == 10:
        break

print(odd_num)


# write a program that takes a number as input and prints its multiplication table up to 10 using a for loop.
print("\n A program that takes a number as input and prints its multiplication table up to 10 using a for loop")
x=int(input("Enter a number:"))
y=list(range(0,11))
z=[]
for i in y:
    w=i*x
    z.append(w)
print(z)

# write a program that counts and prints the number of even numbers between 1 and 50 using a for loop
print("\na program that counts and prints the number of even numbers between 1 and 50 using a for loop")
num1=list(range(1,51))
even=[]
for i in num1:
    if i%2 ==0:
        even.append(i)
z=len(even)
print(f"total number of even numbers in the range is {z}")
print(even)
# ls1 = [ (“Jay”, ‘20’), (“Mo”, ‘30’), (“Mya”, ‘32’) ]
# Display the total quantity of the 3 above.
print("\n Display the total quantity of the 3 .")
ls1 = [ ("Jay", '20'), ("Mo", '30'), ("Mya", '32') ]
print(type(ls1[1]))
x=list(ls1[0])
y=list(ls1[1])
z=list(ls1[2])
x.extend(y)
x.extend(z)
print(x)
w=0
for i in x[1:len(x):2]:
    w=w+int(i)
print(f"TOTAL IS: {w}")




# 8.Write a program that lets the user input a password. Give them only 4 attempts 
# to check the passwords entered against “admin@123”. If the password is correct access is granted. 
# After you show them a message , the account is blocked.
print("\na program that lets the user input a password. Give them only 4 attempts")
num1 = list(range(0,4))
attempts=4
correct_pin="admin@123"
for i in num1:
    pin=input("Enter pin:").strip().lower().replace(" ","")
    
    if pin==correct_pin:
        print("Access granted")
        print("You are now Loged in")
        break
    else:
        rmattemps=attempts-i
        if rmattemps>0:
            print(f"wrong pin try again {rmattemps} attempts remaining")
        else:
            print("Account is Blocked")