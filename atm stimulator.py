balance = 10000
pin = "1234"
history = []

print("====== Welcome to Python Bank ======")

entered_pin = input("Enter your 4-digit PIN: ")

if entered_pin != pin:
    print("❌ Incorrect PIN!")
else:
    while True:
        print("\n------ ATM MENU ------")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transaction History")
        print("5. Change PIN")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print(f"\nCurrent Balance: ₹{balance}")

        elif choice == "2":
            amount = float(input("Enter amount to deposit: ₹"))
            balance += amount
            history.append(f"Deposited ₹{amount}")
            print("✅ Money Deposited Successfully!")

        elif choice == "3":
            amount = float(input("Enter amount to withdraw: ₹"))

            if amount <= balance:
                balance -= amount
                history.append(f"Withdrawn ₹{amount}")
                print("✅ Please collect your cash.")
            else:
                print("❌ Insufficient Balance!")

        elif choice == "4":
            print("\n------ Transactions ------")
            if history:
                for item in history:
                    print(item)
            else:
                print("No Transactions Yet!")

        elif choice == "5":
            old = input("Enter Current PIN: ")

            if old == pin:
                new = input("Enter New PIN: ")
                pin = new
                print("✅ PIN Changed Successfully!")
            else:
                print("❌ Wrong PIN!")

        elif choice == "6":
            print("\nThank you for using Python Bank!")
            break

        else:
            print("❌ Invalid Choice!")