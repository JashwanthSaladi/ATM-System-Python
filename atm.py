# ATM System
correct_pin = "5555"
balance = 10000
entered_pin= input("Enter your ATM pin ")
if entered_pin==correct_pin:
    print("\nLogin Successful!")
    while True:
        print("\n----- ATM MENU -----")
        print("1.Check Balance")
        print("2.Deposit")
        print("3.Withdraw")
        print("4.Exit")
        choice =input("Enter your choice(1-4): ")
        if choice == "1":
            print("Available Balance: ₹", balance)
        elif choice == "2":
            amount = float(input("Enter amount to deposit: ₹"))
            if amount > 0:
                balance=balance+amount
                print("Deposit Successful")
                print("Updated Balance: ₹", balance)
            else:
                print("Invalid amount!")
        elif choice == "3":
            amount = float(input("Enter amount to withdraw: ₹"))
            if amount <= balance:
                balance=balance-amount
                print("Withdraw Successful")
                print("Remaining Balance: ₹", balance)
            else:
                print("Insufficient Balance!")
        elif choice == "4":
            print("Successfully completed")
            break
        else:
            print("Invalid choice")
else:
    print("Invalid pin")