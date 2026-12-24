from expense_manager import add_expense,delete_expenses,view_expenses,search_expenses
from report import total_expenses,category_sum
while True:
    print("\n=======EXPENSE TRACKER=======\n")
    print("1.Add Expense\n")
    print("2.View Expense\n")
    print("3.Search Expense\n")
    print("4.Delete Expense\n")
    print("5.Total Expense\n")
    print("6.Category Summary\n")
    print("7.Exit")
    print("\n=============================")
    try:
        choice = input("\nEnter Your Choice: ")
        match choice:
            case "1":
                add_expense()
            case "2":
                view_expenses()
            case "3":
                search_expenses()
            case "4":
                delete_expenses()
            case "5":
                total_expenses()
            case "6":
                category_sum()
            case "7":
                print("\nThank you for using Expense Tracker!!")
                break
            case _:
                print("Invalid choice!")
    except ValueError:
        print("Enter valid choice..!")
        
   


