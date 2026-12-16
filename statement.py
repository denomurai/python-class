# if Statement
if(20>10):
    print("is greater then 10")

# if else statement
if(20>50):
    print("20 is greater")
else:
    print("20 is less than")

password="Admin123"
correct_password="Admin123"

if correct_password==password:
    print('Access Granted')
else:
    print('Access Denied')

# check if a variable temperature is above 30 print to hot otherwise print normal temperatue
x=int(input("Enter temperature"))
if x > 30:
    print("Too Hot")
else:
    print("Normal Temperture")


# if elif else statement

age=70
if age>60:
    print("Old")
elif age>25:
    print("Adult")
elif age>14:
    print("Teenager")
else:
    print("Child")


# Check if a variable temperature is above 40 print too hot, temperature above 25 print normal temperatur, temberature above 15 print warm temperature otherwise print cold temperature

temp=45

if temp>40:
    print("Too Hot")
elif temp>25:
    print("Normal temperature")
elif temp>15:
    print("Warm Temperature")
else:
    print("Cold Temperature")
