from storage import load_expenses,save_expenses
from datetime import date
def add_expense():
    exp=load_expenses()
    exp_id=max((expense["id"] for expense in exp),default=0)+1
    category=input("\nEnter Category: ")
    description=input("Enter Description: ")
    try:
        amount=float(input("Enter amount: "))
        if amount<=0:
            print("Amount must be greater than zero")
            return
    except ValueError:
        print("\nEnter a valid amount!!")
        return
    expense={
        "id":exp_id,
        "date": str(date.today()),
        "category":category,
        "description":description,
        "amount":amount
    }
    exp.append(expense)
    save_expenses(exp)
    print("\nExpense added successfully..!!")
def view_expenses():
    exp=load_expenses()
    print("\nExpenses are:")
    for expense in exp:
        print("\nID: ",expense["id"])
        print("DATE: ",expense["date"])
        print("CATEGORY: ",expense["category"])
        print("DESCRIPTION: ",expense["description"])
        print("AMOUNT: RS.",expense["amount"])
        print()
def search_expenses():
    exp=load_expenses()
    search=input("\nEnter Search Category:")
    found=False
    for expense in exp:
        if search.strip().lower()==expense["category"].strip().lower():
            print("\nID: ",expense["id"])
            print("DATE: ",expense["date"])
            print("CATEGORY: ",expense["category"])
            print("DESCRIPTION: ",expense["description"])
            print("AMOUNT: Rs.",expense["amount"])
            print()
            found=True

    if not found:
        print("\nNo matching expenses found...!!")
def delete_expenses():
    try:
        expense_id=int(input("\nEnter Expense ID to delete: "))
        exp=load_expenses()
        remove_item=False
        for expense in exp:
            if expense_id==expense["id"]:
                exp.remove(expense)
                remove_item=True
                break
        if remove_item:
            save_expenses(exp)
            print("\nExpense deleted successfully..!!")
        else:
            print("\nMatching ID is not found")
    except ValueError:
        print("\nEnter Valid ID!")
  



