import database
from database import session
from datetime import datetime, timedelta
def add_vault():
    vault_name = input("Enter vault name: ").upper()
    vault_amount = float(input("Enter amount in vault: ").strip())

    new_vault = database.Vault(
        vault_name = vault_name,
        vault_amount = vault_amount
    )

    session.add(new_vault)
    session.commit()
    print(f"Vault with name {vault_name} added successfully...")

def lender_exists(name: str):
    lender = session.query(database.Borrowing).filter_by(lender_name = name).first()
    if not lender:
        return
    return lender

def borrower_exists(name: str):
    borrower = session.query(database.Lending).filter_by(borrower_name = name).first()
    if not borrower:
        return
    return borrower

def get_vault(name: str):
    vault = session.query(database.Vault).filter_by(vault_name = name).first()
    if not vault:
        return
    return vault

def get_expense(name: str):
    expense = session.query(database.Expens).filter_by(expense_name = name).first()
    if not expense:
        return
    return expense

def borrow_money():
    lender = input("Enter name of lender: ").upper().strip()
    amount = float(input("Enter amount to borrow: ").strip())
    interest = int(input("Enter the interest charges: ").strip())
    duration = int(input("Enter the duration of loan: ").strip())

    destination = input("Enter the vault to which the money goes: ").upper().strip()

    if amount > 1000:
        print("Hold on! You cant lend more than Ksh. 1000 on first lending!")
        return

    lending = lender_exists(lender)
    if lending:
        balance = lending.amount_borrowed
        limit = lending.limits
        if limit < amount:
            print("You cant borrow amount more than the limit. Try again...")
            return
        print(f"Current balance you owe is Ksh.{balance}.\nThe total amount you'll owe will be Ksh. {balance + amount}")
    choice = input("Do you wish to continue borrowing? [Y/N]: ").upper()
    if choice == "Y":
        new_loan = database.Borrowing(
            lender_name = lender,
            amount_borrowed = amount,
            interest = interest,
            duration = duration
        )
        vault = get_vault(destination)

        if not vault:
            print("No vault by that name. Please make one")
            return

        vault.vault_amount += amount

        session.add(new_loan)
        session.commit()
        print(f"Successfully borrowed {amount} from {lender}")
    elif choice == "N":
        print("You just saved yourself...")
        return
    else:
        print("Wrong choice. It should be Y for yes or N for no. Try again...")
        

def lend_money():
    borrower = input("Enter name of borrower: ").upper().strip()
    amount = float(input("Enter amount to lend: ").strip())
    interest = int(input("Enter the interest charges: ").strip())
    duration = int(input("Enter the duration of loan: ").strip())
    source = input("Enter the vault from which you want to lend: ").upper().strip()

    if amount > 1000:
        print("Hold on! You cant lend more than Ksh. 1000 on first lending!")
        return

    borrowing = borrower_exists(borrower)
    if borrowing:
        amount_lent = borrowing.amount_lent
        limit = borrowing.limit
        status = borrowing.status

        if amount > limit:
            print("You cant lend out more than the limit...")
            return
        if status == "defulted":
            print(f"{borrowing.borrower_name} defaulted in one of the loans...")
            return
        print(f"Amount {borrowing.borrower_name} owes you is Ksh. {amount_lent}. The total amount they'll be owing will be Ksh. {amount}")

    choice = input("Do you wish to continue lending the money? [Y/N]: ").upper().strip()
    if choice == "Y":
        vault = get_vault(source)
        if not vault:
            print("Vault doesn't exist. Please make one...")
            return
        if vault.vault_amount < amount:
            print(f"Oops! Not enough money in {source}. Try another one!")
            return
        new_lend = database.Lending(
            borrower_name = borrower,
            amount_lent = amount,
            interest = interest,
            duration = duration
        )
        vault.vault_amount -= amount

        session.add(new_lend)
        session.commit()
        print(f"Successfully lent {amount} to {borrower} from {source} vault.s")
    elif choice == "N":
        print("You just saved yourself...")
        return
    else:
        print("Wrong choice. It should be Y for yes or N for no.")

def add_expenses():
    expense_name = input("Enter name of the expense: ").upper().strip()
    expense_type = input("Enter the type of expense(Primary/Secondary): ").upper().strip()
    expense_total = float(input("Enter total amount for the expense: ").strip())
    occurence_date = datetime.strptime(input("Enter date of occurence: ").strip(), "%d-%m-%Y")
    source = input("Enter the vault from which you want to spend: ").strip().upper()

    
    vault = get_vault(source)
    if not vault:
        print("Vault not found. Please make one...")
        return
    if vault.vault_amount < expense_total:
        print(f"Not enough money in {vault.vault_name} vault.") 
        return

    new_expense = database.Expens(
        expense_name = expense_name,
        expense_type = expense_type,
        total_amount = expense_total,
        occurence_date = occurence_date
    )

    vault.vault_amount -= expense_total

    session.add(new_expense)
    session.commit()
    print(f"Successfully added  {expense_name} to expenses...")

def show_vaults():
    vaults = session.query(database.Vault).all()
    count = 1
    print("\n")
    total = 0
    for vault in vaults:
        print(f"{count}.\t{vault.vault_name}\t{vault.vault_amount}")
        total += vault.vault_amount
        count += 1
    print("\n")
    print(f"Total amount in vaults is {total}")
    print("\n")

def show_borrowings():
    loans = session.query(database.Borrowing).all()
    count = 1
    total = 0
    print("\n")
    for loan in loans:
        date_of_expiry = loan.date_borrowed + timedelta(days=loan.duration)
        print(f"{count}. |{loan.lender_name} |{loan.amount_borrowed} |{loan.interest} |{loan.date_borrowed} |{loan.duration} |{date_of_expiry}")
        count += 1
        total += loan.amount_borrowed

    print("\n")
    print(f"Total amount borrowed is {total}")
    print("\n")

def show_lendings():
    lends = session.query(database.Lending).all()
    count = 1
    total = 0
    print("\n")
    for lend in lends:
        date_of_expiry = lend.date_lent + timedelta(days=lend.duration)
        print(f"{count}. |{lend.borrower_name} |{lend.amount_lent} |{lend.interest} |{lend.date_lent} |{lend.duration} |{date_of_expiry}")
        count += 1
        total += lend.amount_lent

    print("\n")
    print(f"Total amount lent is {total}")
    print("\n")

def show_expenses():
    exps = session.query(database.Expens).all()
    count = 1
    total = 0
    print("\n")
    for exp in exps:
        print(f"{count}. |{exp.expense_name} |{exp.expense_type} |{exp.total_amount} |{exp.occurence_date}")
        total += exp.total_amount
        count += 1
    print("\n")
    print(f"Total amount you'll spend is {total}")
    print("\n")

def repay_loan(lender: str, amount: float):
    borrowings = lender_exists(lender)
    if not borrowings:
        print("You owe that one nothing...")
        return
    borrowings.amount_borrowed -= amount
    session.commit()

    borrowings = lender_exists(lender)
    if borrowings.amount_borrowed == 0:
        print("Loan cleared!!")
    elif borrowings.amount_borrowed < 0:
        print(f"You paid more. Now they owe you {borrowings.amount_borrowed}")
    else:
        print(f"Amount remaining to pay is {borrowings.amount_borrowed}")

def clear_borrower(borrower: str, amount: float, vault: str):
    lendings = borrower_exists(borrower)
    if not lendings:
        print("That one owes you nothing...")
        return
    lendings.amount_lent -= amount
    update_vault(vault, amount)
    session.commit()

    lendings = borrower_exists(borrower)
    if lendings.amount_lent == 0:
        print("Loan cleared!!")
    elif lendings.amount_lent < 0:
        print(f"They paid more. Now you owe them {lendings.amount_lent}")
    else:
        print(f"Amount remaining to pay is {lendings.amount_lent}")

def update_vault(name: str, amount: float):
    vault = get_vault(name)
    if not vault:
        print("Vault not found. Please make one...")
        return
    vault.vault_amount += amount
    session.commit()
    print(f"Vault {name} updated successfully! Balance in vault is Ksh. {vault.vault_amount}")
    

def main():
    actions = [
        "Add Vault",
        "Borrow Money",
        "Lend Money",
        "Add Expense",
        "View Vault",
        "View Borrowings",
        "View Lendings",
        "View Expenses",
        "Update Vaults",
        "Repay Loan",
        "Clear Borrower"
    ]
    while True:
        count = 1
        for action in actions:
            print(f"{count}. {action}")
            count += 1
            if count > len(actions):
                count = 0
        choice = int(input("Enter choice from above: "))
        if choice == 1:
            add_vault()
        elif choice == 2:
            borrow_money()
        elif choice == 3:
            lend_money()
        elif choice == 4:
            add_expenses()
        elif choice == 5:
            show_vaults()
        elif choice == 6:
            show_borrowings()
        elif choice == 7:
            show_lendings()
        elif choice == 8:
            show_expenses()
        elif choice == 9:
            vault_name = input("Enter vault name: ").upper().strip()
            amount = float(input("Enter amount: ").strip())
            update_vault(vault_name, amount)
        elif choice == 10:
            lender = input("Enter Lender name: ").upper().strip()
            amount_repay = float(input("Enter amount: ").strip())
            repay_loan(lender, amount_repay)
        elif choice == 11:
            borrower = input("Enter Borrower name: ").upper().strip()
            amount_paid = float(input("Enter amount: ").strip())
            vault = input(f"Enter the vault from which {borrower} borrowed: ")
            clear_borrower(borrower, amount_paid, vault)
        else:
            print("Wrong choice...")
            continue


if __name__ == "__main__":
    main()
