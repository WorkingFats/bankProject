# My Bank Application
# Bank supports following operations:
# 1. Creating a new account for multiple costumers
# 2. Deposit and Withdraw the money from bank account
# 3. View bank balance for the particular costumer

# BASE CLASS : INITAL INTERACTION WITH COSTUMER

#imports
import os
from createNewAcc_MyBank import *
from bankDatabase_MyBank import *
from bankTransactions_MyBank import *

class MyBank:
   # Contains basic information about bank
   # Has all the information about accounts in the bank
   # bank account dict structure: {AccountNum : {balance:0, 
   #                                             createdOn:15072023,
   #                                             accHolderName:"",
   #                                             accHolderMobile:0,
   #                                             accHolderEmail:"",
   #                                             isAdult:True}}

   __bankName: str = "My Bank Pvt. Ltd."
   __established: int = 2023
   __establisedBy: str = "Hrushikesh Patil"
   __numberAccounts: int = 0
   __bankAccounts: dict = accHolderInfo
   
   def __init__(self):
      self.name = MyBank.__bankName
      self.established = MyBank.__established
      self.database = Database()

   @property
   def getBankInfo(self):
      return self.name, self.established

   def checkAccNumber(self, accNumber):
      if accNumber == int(accNumber % 1e8):
         if not self.database.checkAccountInDatabase(accNumber):
            return 0
         return 1
      return 0

   def getBankAccInfoForAcc(self, accNumber):
      return self.database.getDatabaseContentForAcc(accNumber)

class GetInput(MyBank):
   
   __mDispString = "Press 1: To Withdraw or deposit money \n"\
                 +"Press 2: To View Account Balance \n"\
                 +"Enter your choice: "

   __mReceiveAccNum = "Enter your 6 digit Account Number:  "
   
   __mExitNumber = 0

   def __init__(self):
      super().__init__()
      self.bankName = self.name
      self.estYear = self.established
      self.createAcc = newAccount()
      self.transaction = Transactions()

   def screenDisplay(self):
      print("*" * 100)
      print(f"{self.bankName}".rjust(50))
      print(f"Established: {self.established}","Yavatmal".rjust(82))
      print("*" * 100)
      self.getInputToCreateNewAcc()

   def getInputToCreateNewAcc(self):
      print("Hello, Welcome to the bank system")
      while True:
         mainInput = int(input("\nNote:To create a new account enter 1"+"\n"+GetInput.__mReceiveAccNum))
         if mainInput == 6261:
            import signal
            os.kill(os.getpid(), signal.SIGTERM)
         if mainInput == 1:
            self.createAcc.createNewAccount()
         elif self.checkAccNumber(mainInput):
            accHolderName = self.database.getAccHolderName(mainInput)
            print(f"\nHello {accHolderName}, Welcome to {self.name}")
            while True:
               print('\n')
               optionInput = int(input(GetInput.__mDispString))
               if optionInput == 6261:
                  break
               if optionInput == 1:
                  transChoice = int(input("Press 1: Deposit Money \nPress 2: Withdraw Money"))
                  if transChoice == 1:
                     inputMoney = float(input("Enter the amount to be deposited   "))
                     self.transaction.depositMoney(mainInput, float(inputMoney))
                  elif transChoice == 2:
                     inputMoney = float(input("Enter the amount to be withdrawn from account   "))
                     self.transaction.withdrawMoney(mainInput, float(inputMoney))
               if optionInput == 2:
                  accBalance = self.database.getAccHolderBalance(mainInput)
                  print(f"Your account balance:  {accBalance}\n")
         else:
            print("\nTHIS ACCOUNT IS NOT PRESENT")


def runTest():
   # list = [3,3], target = 6, ans = [0,1]
   numList = [3,3]
   target = 6
   for i in numList:
      for j in numList[numList.index(i)+1:]:
         if target - i == j:
            print([numList.index(i), numList.index(j)])
            break

if __name__ == "__main__":
   screenInput: GetInput = GetInput()
   screenInput.screenDisplay()
   # runTest()