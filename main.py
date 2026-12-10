from models.expenses import ExpenseCategory, Expenses
from logics.features import *
from storage.json_file import load_file, save_file



def main():
   print('MENU')
   print(
      "1. Record an expense.\n"
      "2. Enter an expense category.\n"
      "3. View all expenses.\n"
      "4. View expenses by category.\n"
      "5. Calculate total expenses.\n"
      "6. Calculate monthly expenses.\n"
      "7. Search expenses by date.\n"
      "8. Update expenses.\n"
      "9. Delete expenses.\n"
      "10. Generate a monthly expense report.\n"
      "11. Exit"

   )
   while True:

      choice = input('Enter a menu item: ')
      if choice == '11':
         print('Thank you! ')
         print('GoodBye')
         break

      if choice == '2':
         data = load_file()
         c1 = create_new_categories()
         data.category.append(c1)

         save_file(data)
      elif choice == '1':
         expense = create_new_expenses()

         category = input('category to insert: ')
         add_expense_to_category(category, expense)

      elif choice =='3':
         view_all_expenses()

      elif choice == '4':
         search = input('category to search: ')
         search_expense_by_category(search)



      elif choice == '5':
         data = view_total_expenses()
         print('Total Expenses:', data)












if __name__ == "__main__":
    main()
