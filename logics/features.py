from this import d

from models.expenses import ExpenseCategory, Expenses, ToStorage
from storage.json_file import load_file, save_file


def create_new_categories():
   name = input('category name: ')

   return ExpenseCategory(
      category_name=name

   )

def create_new_expenses():
   name = input('Name of item: ')
   price = float(input('Price of item: '))

   return Expenses(
      name=name,
      price_of_item= price
   )




def add_expense_to_category(category_id, expense):
   records = load_file()
   for record in records.category:
      if record.category_name == category_id:
         record.add_expenses(expense)

         save_file(records)
         return 'Saved successfully'
   return False

def view_all_expenses():
   records = load_file()

   for record in records.category:
      for re in record.expenses:
         print('Item Name:', re.name)
         print('Price: ',re.price_of_item)
         print('*'*50)

def view_total_expenses():
   records = load_file()
   total_price = []
   for record in records.category:
      for price in record.expenses:
         total_price.append(price.price_of_item)

   return sum(total_price)

def search_expense_by_category(category):
   records = load_file()
   for record in records.category:
      if record.category_name == category:
         print(f"                {record.category_name.upper()}")
         print('*'*60)
         for re in record.expenses:
            print('Expense Item:', re.name)
            print('Expense Price:', re.price_of_item)
            print('*'*60)
            print()

def calculate_monthly_expenses():
   records = load_file()
   all_price
   for record in records.category:
      for date in record.expenses:
         if _ in date.date_created:
            date.price_of_item
