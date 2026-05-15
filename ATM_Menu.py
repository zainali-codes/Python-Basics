#ATM Menu System

balance = 50000
pin = 1234

print("----- Welcome to ATM -----")

entered_pin = int(input("Enter your PIN: "))

if entered_pin == pin:
    while True:
        print("\n--- ATM MENU ---")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            print("Your current balance is:", balance)

        elif choice == "2":
            amount = int(input("Enter amount to deposit: "))
            if amount > 0:
                balance += amount
                print("Deposit successful!")
            else:
                print("Invalid amount.")

        elif choice == "3":
            amount = int(input("Enter amount to withdraw: "))
            if amount <= balance and amount > 0:
                balance -= amount
                print("Please collect your cash.")
            else:
                print("Insufficient balance or invalid amount.")

        elif choice == "4":
            print("Thank you for using the ATM. Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")

else:
    print("Incorrect PIN. Access denied.")