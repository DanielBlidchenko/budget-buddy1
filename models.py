from abc import ABC, abstractmethod

class Entry(ABC):
    def __init__(self, description="", amount=0.0):
        self.description = description
        self.amount = float(amount)

    @abstractmethod
    def get_amount(self):
        pass

class IncomeEntry(Entry):
    def get_amount(self):
        return float(self.amount)

class ExpenseEntry(Entry):
    def get_amount(self):
        return float(self.amount)

class BudgetManager:
    def __init__(self):
        self.incomes = []
        self.expenses = []

    def add_income(self, entry: IncomeEntry):
        self.incomes.append(entry)

    def add_expense(self, entry: ExpenseEntry):
        self.expenses.append(entry)

    def get_total_income(self):
        total = 0.0
        for i in self.incomes:
            total += i.get_amount()
        return round(total, 2)

    def get_total_expense(self):
        total = 0.0
        for e in self.expenses:
            total += e.get_amount()
        return round(total, 2)

    def get_net_total(self):
        return round(self.get_total_income() - self.get_total_expense(), 2)
