# Take three inputs from a user, separately. Print the largest of the numbers.
#     Hint: Determine what type of data is taken in as input.
x= int(input("Enter a number:"))
y=int(input("Enter a number:"))
z=int(input("Enter a number:"))
if x>y and a>z:
    print(x,"is the largest amongest the three values",y,z)
elif y>z and y>x:
    print(y,"is the largest amongest the three values",x,z)
elif z>x and z>y:
    print(z,"is the largest amongest the three values",x,y)
else:
    print("None of the values is greater",x,y,z)
# 2.Take as input from a user the temperature if the temperature is above 30°C display “The temperature is too high”,if the temperature is above 15 display “Normal temperature” otherwise display “Cold temperature”
temp=float(input("Enter the temperature:"))
if temp>30:
    print("Too Hot")
elif temp>15:
    print("Normal temperature")
else:
    print("Cold Temperature")
# 3.	Write a Python program that checks if a variable x is between 10 and 20 (inclusive)
# and if another variable y is greater than 100. If both conditions are true, print "Conditions met", otherwise print "Conditions not met"
x=int(input("enter value of 'X':"))
y=int(input("enter value of 'y':"))
if (x>10 and x<20) and y>100:
    print("Cintition Met")
else:
    print("Condition not Met")
# 4. Write a Python program that checks if a variable password is equal to the string "secret123". If it is, print "Access   granted", otherwise print "Access denied"
password=input("Enter password: ")
correct_password="secret123"
if password==correct_password:
    print("Access Granted")
else:
    print("Access Denied")
# 5. Write a Python program that checks if a variable student_score is greater than 90. If true, check 
# if the attendance is greater than 80. If both conditions are true, print "Excellent student", 
# otherwise print "Good score, but attendance needs improvement"
student_score= int(input("Enter student score:"))
attendance = int(input("Enter the attendance score:"))
if student_score>90 and attendance>80:
    print("Excellent student")
else:
    print("Good score, but attendance needs improvement")