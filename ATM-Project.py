# %%
user = "Honey vemra"
password = "honey441"
mob = "9548134162"
u_id = input("Enter UserId/Mobile No:- ")
pas = input("Enter Password")
if u_id == user or u_id == mob:
    if pas == password:
        print("Login Done")
    else:
        print("invalid password")
else:
    print("Invalid UserID/Mobile No:-")

# %%
n = int(input("Enter number:"))
if n > 0:
    if n % 2 == 0:
        print("Even")
    else:
        print("odd")
else:
    print("No is Negative")


# ATM--
name = "Honey Verma"
ac_no = 5622
pincode = "1234"
bal = 5000
print("Welcome", name)

max_attempts = 3
attempts = 0

while attempts < max_attempts:
    pin = input("Enter Your Pin Code:")

    if pin == pincode:
        print("Select Option\n")
        print("Press B for Check Balane\n")
        print("Press W for Withdraw\n")
        print("Press D for Deposit\n")
        print("Press C for change pin\n")
        print("Press N for Update Name\n")
        print("press v for View Profile \n")
        option = input("Enter Your Choice")

        if option == "B":
            print("Current Balance-", bal)

        elif option == "W":
            amount = int(input("Enter Withdrawal Amount"))
            if amount <= bal:
                print("Withdraw Success")
                print("Updated Balance-", bal=bal - amount)
            else:
                print("Insufficient Balance")
        elif option == "D":
            amount = int(input("Enter Deposit Amount"))
            print("Deposit Sucess")
            print("Updated Balance:", bal=amount + bal)
        elif option == "C":
            pin = input("Enter Your Current Pin")
            if pin == pincode:
                new_pin = input("Enter New Pin Code")
                pincode = new_pin
                print("Pin Change Successfully")
            else:
                print("invalid Current Pin Code")
        elif option == "N":
            new_name = input("enter name:")
            name = new_name
            print("Name updated Done")
        elif option == "v":
            print(f" Welcome {name}")
            print(f"Your Ac No- {ac_no1}")
            print(f"Your Current Balance - {bal}")
            print(f"Thanks for using ATM")

        elif option == "exit":
            print("Thanks for using ATM")
            break
        else:
            print("Enter Valid option")
    else:
        attempts += 1
        print("Invalid Attempts")
else:
    print("Three attempts done ,Your ATM is Blocked")
    print("By, Contact Your Branch")

