# Name: Aditi Kumari
# Roll Number: RU-25-10072
# Unit: 3
# Question Number: 3.1
# Program: Multi-Account Banking Application

from decimal import Decimal, InvalidOperation
class BankAccount:
    total_accounts=0
    interest_rate=Decimal('4')
    def __init__(self,number):
        if not self.validate_account_number(number): raise ValueError('Use six digits')
        self._account_number=number; self.__balance=Decimal('0'); self.history=[]
        BankAccount.total_accounts+=1
    @staticmethod
    def validate_account_number(number): return len(number)==6 and number.isascii() and number.isdigit()
    @classmethod
    def update_interest_rate(cls,rate):
        if not rate.is_finite() or rate<0: raise ValueError('Invalid rate')
        cls.interest_rate=rate
    def deposit(self,amount):
        if not amount.is_finite() or amount<=0: raise ValueError('Invalid amount')
        self.__balance+=amount; self.history.append(f'Deposit {amount}')
    def withdraw(self,amount):
        if not amount.is_finite() or not 0<amount<=self.__balance: raise ValueError('Invalid amount or insufficient balance')
        self.__balance-=amount; self.history.append(f'Withdrawal {amount}')
    def transfer(self,other,amount):
        if other is self: raise ValueError('Choose another account')
        self.withdraw(amount); other.deposit(amount)
        self.history.append(f'Transfer to {other._account_number}: {amount}')
        other.history.append(f'Transfer from {self._account_number}: {amount}')
    def display(self): print(self._account_number,'Balance:',self.__balance,'History:',self.history)
accounts={}
while True:
    c=input('1 Create 2 Deposit 3 Withdraw 4 Transfer 5 Display 6 Interest 0 Exit: ')
    if c=='0': break
    try:
        if c=='6': BankAccount.update_interest_rate(Decimal(input('Rate: ')))
        elif c in ('1','2','3','4','5'):
            n=input('Account number: ')
            if c=='1':
                if n in accounts: raise ValueError('Duplicate account')
                accounts[n]=BankAccount(n)
            else:
                a=accounts[n]
                if c=='5': a.display()
                elif c=='4': a.transfer(accounts[input('Destination: ')],Decimal(input('Amount: ')))
                elif c=='2': a.deposit(Decimal(input('Amount: ')))
                else: a.withdraw(Decimal(input('Amount: ')))
        else: print('Invalid choice'); continue
        print('Accounts:',BankAccount.total_accounts,'Interest:',BankAccount.interest_rate)
    except (ValueError,KeyError,InvalidOperation) as e: print('Error:',e)
