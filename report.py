from storage import load_expenses
def total_expenses():
    exp=load_expenses()
    total=sum(expense["amount"] for expense in exp)
    if not exp:
        print("No expenses available!")
        return
    print("\nTotal Expense is: Rs.",total)
def category_sum():
    exp=load_expenses()
    d={}
    if not exp:
        print("\nNo expenses available!")
        return
    for expense in exp:
        category=expense["category"]
        amount=expense["amount"]
        if category in d:
            d[category]+=amount
        else:
            d[category]=amount
    print("\n---CATEGORY WISE EXPENSES---")
    for cat in d.keys():
        print(f"{cat}: Rs.{d[cat]}")
    
