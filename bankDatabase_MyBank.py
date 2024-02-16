# Database for My Bank

#imports
import json
import os
from createNewAcc_MyBank import *

accHolderInfo = {}
accHolderTransactionInfo = {}

class Database:

   __baseFilePath = "E:\Personal\Cpp\FileCreated\MyBankDatabase.json"
   __allAccountData = {}

   def __init__(self):
      self.databaseName = "My Bank Database"

   @property
   def getAccountNumbers(self):
      if os.path.getsize(Database.__baseFilePath) > 0:
         Database.__allAccountData = self.jsonFileHandler
         return list(Database.__allAccountData.keys())
      return 0

   @property
   def jsonFileHandler(self):
      with open(Database.__baseFilePath, 'r') as databaseHandle:
         Database.__allAccountData = json.load(databaseHandle)
      if Database.__allAccountData:
         return Database.__allAccountData

   def getAccHolderName(self, accNumber:int):
      accAllInfo = Database.__allAccountData[str(accNumber)]
      if accAllInfo: return accAllInfo['Acc. Holder Name']

   def getAccHolderBalance(self, accNumber: int):
      accAllInfo = Database.__allAccountData[str(accNumber)]
      if accAllInfo : return accAllInfo['Balance']

   def writeInDatabase(self, accountInformation: any):
      with open(Database.__baseFilePath, 'w+') as databaseWriter:
         json.dump(accountInformation, databaseWriter)
      if os.path.getsize(Database.__baseFilePath) > 0:
         return 1
      return 0

   def checkAccountInDatabase(self, accountNumber: int):
      Database.__allAccountData = self.jsonFileHandler
      if Database.__allAccountData and str(accountNumber) in Database.__allAccountData.keys():
         return 1
      return None

   def updateDatabaseEntries(self, accountNumber:int, accountData:any = None):
      if accountNumber:
         if str(accountNumber) in Database.__allAccountData.keys() and accountData is None:
            if self.writeInDatabase(Database.__allAccountData):
               # display the balance
               balance = Database.__allAccountData[str(accountNumber)]["Balance"]
               print(f"Your account balance:  {balance}\n")
         if str(accountNumber) in Database.__allAccountData.keys() and accountData is not None:
            accountDetails = Database.__allAccountData[str(accountNumber)]
            for key, val in accountData.items():
               accountDetails[key] = val
            Database.__allAccountData[str(accountNumber)] = accountDetails
            if self.writeInDatabase(Database.__allAccountData):
               return 1
         if not str(accountNumber) in Database.__allAccountData.keys() and accountData is not None:
            Database.__allAccountData[str(accountNumber)] = accountData
            if self.writeInDatabase(Database.__allAccountData):
               return 1
      return 0
   
   #def 