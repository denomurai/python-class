age = int(input("Enter your age:"))
if age>18:
    license=input("Do you have a drivers license: yes/no:").lower()
    if license=="yes":
        print("you are eligible to drive")
    else:
        print("you are not eligible to drive")
else:
    print("You are too young to drive")


credit_score=int(input("Enter credit score:"))
annual_income=int(input("Enter annual income:"))
if credit_score>700:
    if annual_income>50000:
        print("Loan Aproved")
    else:
        print("Income requirement not met")
else:
    print("credit score too low")