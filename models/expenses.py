from typing import ClassVar
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field
from datetime import date


class Expenses(BaseModel):

   model_config = ConfigDict(validate_assignment=True)



   expense_id:str =Field(default_factory=lambda:uuid4().hex[:8], max_length=8, min_length=8)
   date_created:date = Field(default_factory=lambda:date.today())

   name:str
   price_of_item:float = Field(default=0.0)




class ExpenseCategory(BaseModel):
   category_id:str = Field(default_factory=lambda:uuid4().hex[:8], max_length=8, min_length=8)
   category_name:str
   expenses:list[Expenses] = Field(default_factory=list)


   def add_expenses(self, expenses:Expenses):
      self.expenses.append(expenses)


class ToStorage(BaseModel):
   category:list[ExpenseCategory] = Field(default_factory=list)
