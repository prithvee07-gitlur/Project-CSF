balance = 10000.00

while True:
    print("Welcome to the ATM ")
    print("--------------------")
    print("1. Check Balance")
    print("2. Withdraw Money")
    print("3. Exit")
    print("--------------------")

    choice = input("Please select an option (1-3): ")

    if choice == '1':
        print(f"Your current account balance is: ${balance:.2f}")

    elif choice == '2':
        try:
            amount_to_withdraw = float(input("Enter the amount you wish to withdraw: $"))

            if amount_to_withdraw <= 0:
                print("Error: Withdrawal amount must be a positive number.")
            elif amount_to_withdraw > balance:
                print("Error: Insufficient funds.")
                print(f"Your available balance is ${balance:.2f}")
            else:
                balance -= amount_to_withdraw  
                print(f"✅ Withdrawal successful! Please take your cash: ${amount_to_withdraw:.2f}")
                print(f"Your new account balance is: ${balance:.2f}")

        except ValueError:
            print("Error: Invalid input. Please enter a valid number.")

    elif choice == '3':
        print("Thank you for using the ATM. Have a great day! ")
        break 

    else:
        print("Error: Invalid option selected. Please choose from 1, 2, or 3.")