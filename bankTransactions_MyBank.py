# class to update transactions in database for account

from bankDatabase_MyBank import *

class Transactions:

   __accountInfo = 0.0

   __newAccBalance: float = 0.0

   def __init__(self):
      self.database = Database()

   def __getInformationForAccount(self, accNumber):
      Transactions.__accountInfo = self.database.getAccHolderBalance(accNumber)
      if Transactions.__accountInfo is not None:
         return Transactions.__accountInfo
      return 0

   def depositMoney(self, accNumber: int, depositMoney: float):
      Transactions.__accountInfo = Transactions.__getInformationForAccount(self, accNumber)
      Transactions.__newAccBalance = round(Transactions.__accountInfo + float(depositMoney),2)
      balKeyValDict = {'Balance': Transactions.__newAccBalance}
      if self.database.updateDatabaseEntries(accNumber, balKeyValDict):
         print(f"Deposited {depositMoney} in {accNumber}")
         print(f"Your new account balance is {Transactions.__newAccBalance}")

   def withdrawMoney(self, accNumber: int, withdrawMoney: float):
      Transactions.__accountInfo = Transactions.__getInformationForAccount(self, accNumber)
      Transactions.__newAccBalance = round(Transactions.__accountInfo - float(withdrawMoney),2)
      balKeyValDict = {'Balance': Transactions.__newAccBalance}
      if self.database.updateDatabaseEntries(accNumber, balKeyValDict):
         print(f"You have withdrawn {withdrawMoney} in {accNumber}")
         print(f"Your new account balance is {Transactions.__newAccBalance}")