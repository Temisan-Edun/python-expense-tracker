
from pathlib import Path
from models.expenses import ToStorage, ExpenseCategory

DATA_FILE = Path('Expense_Records')
FILE = DATA_FILE / 'records.json'

def create_file():
   DATA_FILE.mkdir(parents=True, exist_ok=True)

def load_file():
   create_file()

   if not FILE.exists():
      return ToStorage()

   data = FILE.read_text(encoding='utf-8')

   return ToStorage.model_validate_json(data)

def save_file(data):
   create_file()

   FILE.write_text(
      data.model_dump_json(indent=4),
      encoding='utf-8'
   )
