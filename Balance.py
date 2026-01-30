class BankAccount:
    ROI = 10.5

    def __init__(self, Name, Amount):
        self.Name = Name
        self.Amount = Amount

    def Display(self):
        print("Account Holder Name:", self.Name)
        print("Account Balance:", self.Amount)

    def Deposit(self):
        deposit_amount = float(input("Enter deposit amount: "))
        self.Amount += deposit_amount
        print("Amount deposited successfully.")

    def CalculateInterest(self):
        interest = (self.Amount * BankAccount.ROI) 
        return interest

Obj1 = BankAccount("gauri", 50000)
Obj2 = BankAccount("Messi", 75000)

Obj1.Display()
Obj1.Deposit()
print("Interest:", Obj1.CalculateInterest())

Obj2.Display()
Obj2.Deposit()
print("Interest:", Obj2.CalculateInterest())
