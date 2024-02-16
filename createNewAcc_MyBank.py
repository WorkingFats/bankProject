# creating a new account.
# to create a new account you need:
# 1. Account Holder Name
# 2. Account Holder Phone
# 3. Account Holder Email
# 4. Account Holder Age

import datetime
from bankDatabase_MyBank import *
from MyBank_PythonApplication import *


class newAccount:
   # default fields
   __accHolderName = None
   __accHolderPhone = None
   __accHolderEmail = None
   __accHolderAge = None
   __accCreatedOn = None

   __intialAccNumber = 16070000
   __accBalance = 0.00
   __accBalanceStr = "Balance"
   __accCreatedOnStr = "Created On"
   __accHolderNameStr = "Acc. Holder Name"
   __accHolderMobileStr = "Acc. Holder Mobile Number"
   __accHolderEmailStr = "Acc. Holder Email"
   __accHolderIsAgeStr = "Acc. Holder Age"


   def __init__(self):
      self.accHolderInfo = accHolderInfo
      self.TransInfo = accHolderTransactionInfo
      self.databaseHandler = Database()


   def createNewAccount(self):
      print(f"\nThank you for choosing My Bank\n")
      newAccount.__accHolderName = input(f"Please enter your name:  ")
      newAccount.__accHolderAge = int(input(f"Please enter your age:  "))
      newAccount.__accHolderEmail = input(f"Please enter your email:  ")
      newAccount.__accHolderPhone = int(input(f"Please enter your phone number:  "))
      self.createAcc()

   def createAcc(self):
      accNumber = self.generateNewAccNumber()
      newUserInfo = self.generateNewAccInfo(accNumber)
      accData = newUserInfo[accNumber]
      output = self.databaseHandler.updateDatabaseEntries(accNumber, accData)
      if output:
         print(f"Congratulations {newAccount.__accHolderName}, your account has been created.")
         print(f"Your account number is {accNumber}")


   def generateNewAccInfo(self, accNumber: int):
      if not accNumber in self.accHolderInfo and accNumber not in self.TransInfo:
         self.accHolderInfo[accNumber] = {}
         self.TransInfo[accNumber] = {}

         if self.accHolderInfo[accNumber].__len__() == 0:
            self.accHolderInfo[accNumber][newAccount.__accBalanceStr] = newAccount.__accBalance
            self.accHolderInfo[accNumber][newAccount.__accCreatedOnStr] = self.getAccCreatedOn()
            self.accHolderInfo[accNumber][newAccount.__accHolderNameStr] = newAccount.__accHolderName
            self.accHolderInfo[accNumber][newAccount.__accHolderIsAgeStr] = newAccount.__accHolderAge
            self.accHolderInfo[accNumber][newAccount.__accHolderMobileStr] = newAccount.__accHolderPhone
            self.accHolderInfo[accNumber][newAccount.__accHolderEmailStr] = newAccount.__accHolderEmail
            self.accHolderInfo[accNumber]["Is Adult"] = self.checkAdult(newAccount.__accHolderAge)

            return self.accHolderInfo
      return 0

   def generateNewAccNumber(self):
      allAccNumbers = self.databaseHandler.getAccountNumbers
      if allAccNumbers and len(allAccNumbers):
         newAccNumber = int(allAccNumbers[-1]) + 1
      else:
         newAccNumber = newAccount.__intialAccNumber
      return newAccNumber

   def checkAdult(self, age: int):
      if age is None:
         return False
      if age <= 0 or age <= 15 or age >= 110:
         return False
      return True

   def getAccCreatedOn(self):
      return str(datetime.datetime.now().strftime("%A, %d %B %Y"))