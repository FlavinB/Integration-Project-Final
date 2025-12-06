"""
Basic Finance Tracker
"""
__author__ = "Brendan Flavin"

print("Welcome to your own basic finance tracker.\n\n")

# Input User Name
name = input("Please enter your name: ")
print("\nHello " + name + ". Let's get your finances organized.\n")


# Safe Input Function
def get_float(prompt):
    """Safely gets a float value from a use; avoids crashing on bad input."""
    user_input = input(prompt)

    try:
        return float(user_input)
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return get_float(prompt)  # recursion instead of a loop


# Initial Balance Input
balance = get_float("Enter your starting balance: $")
print("Great! Your account starts with $", format(balance, ".2f"), "\n",
      sep="")


# Update Balance Function
def update_balance(current_balance, current_amount, transaction_type):
    """Updates and returns new balance based on transaction type."""
    # transaction type.
    if transaction_type == "deposit":
        current_balance += current_amount
    elif transaction_type == "withdraw":
        current_balance -= current_amount
    else:
        print("Unknown transaction type.")
    return current_balance


# Compare Balance Function
def compare_balances(old, new):
    """Compares balances and prints relational results."""
    if new > old:
        print("Your balance increased!")
    elif new < old:
        print("Your balance decreased!")
    else:
        print("No change in your balance.")
    print("Old balance: $", format(old, ".2f"), " New balance: $",
          format(new, ".2f"), sep="")


# Menu
print("Let's get started!\n", end="-" * 18)
transactions = []
running = True

while running:
    print("\nMenu Options:")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Balance")
    print("4. Spending Analysis")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ")

    # Adding Income
    if choice == "1":
        amount = get_float("Enter income amount: $")
        oldBalance = balance
        balance = update_balance(balance, amount, "deposit")
        compare_balances(oldBalance, balance)
        transactions.append(("Income", amount))

    # Adding Expenses
    elif choice == "2":
        amount = get_float("Enter expense amount: $")
        oldBalance = balance
        balance = update_balance(balance, amount, "withdraw")
        compare_balances(oldBalance, balance)
        transactions.append(("Expense", amount))

    # Viewing Balance
    elif choice == "3":
        print("\nCurrent balance: $", format(balance, ".2f"), sep="")

    # Spending Analysis
    elif choice == "4":
        if len(transactions) == 0:
            print("\nNo transactions yet.")
        else:
            incomeTotal = sum(a for t, a in transactions if t == "Income")
            expenseTotal = sum(a for t, a in transactions if t == "Expense")
            print("\n--- Spending Summary ---")
            print("Total income: $", format(incomeTotal, ".2f"), sep="")
            print("Total expenses: $", format(expenseTotal, ".2f"), sep="")
            net = incomeTotal - expenseTotal
            print("Net change: $", format(net, ".2f"), sep="")

            # Providing the Analysis
            if expenseTotal > incomeTotal:
                print("Warning: You're spending more than you earn!")
            elif incomeTotal == expenseTotal:
                print("You're breaking even.")
            elif incomeTotal > 0 and expenseTotal == 0:
                print("Excellent — no expenses yet!")
            elif not (expenseTotal > incomeTotal):
                print("You're saving money. Keep it up!")

            # Listing out the transactions
            print("\nHere’s your transaction list:")
            for idx, (t, a) in enumerate(transactions, start=1):
                print(str(idx) + ". " + t + " of $" + format(a, ".2f"))

            # Filtering the transactions
            sort = input(
                "Would you like to filter the transactions to only see "
                "incomes or expenses?\nEnter 'y' or 'yes' if so. Otherwise, "
                "hit enter: ")
            if sort == "y" or sort == "yes":
                validSearch = False
                while not validSearch:
                    search = input("\nEnter 'Income' or 'Expense' to filter: ")
                    if search in ["Income", "Expense"]:
                        print("\nListing all " + format(search.lower(),
                                                        "s") + "s:")
                        for t, a in transactions:
                            if t == search:
                                print(" - " + t + " of $" + format(a, ".2f"))
                        validSearch = True
                    else:
                        print("Invalid search type.")
            else:
                print("Okay, returning to the menu")

    # Exiting the Program
    elif choice == "5":
        close = input(
            "Are you sure you would like to exit the tracker?\nEnter 'y' "
            "or 'yes' if so. Otherwise, hit enter: ")
        if close != "y" and close != "yes":
            print("Okay, returning you to the tracker.")
        else:
            running = False
    else:
        print("Invalid choice. Try again.")

print("\n--- Session Summary ---")
print("Final balance for ", name, ": ", format(balance, ".2f"), sep="")
if balance >= 1000:
    print("Great job saving!")
elif balance >= 0:
    print("You’re staying positive. Nice work!")
else:
    print("Be careful, your balance is negative!")
