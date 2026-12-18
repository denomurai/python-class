my_list = list(range(1,4))
attempts=3
for i in my_list:
    pin=input("Enter pin:")
    correct_pin="1234"
    if pin==correct_pin:
        print("Access granted")
        break
    else:
        rmattemps=attempts-i
        if rmattemps>0:
            print(f"wrong pin try again {rmattemps} attempts remaining")
        else:
            print("Account Blocked")