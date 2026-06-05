class BankAccount:
    def __init__(self,name,acc_no,balance=0):
        self.name=name
        self.acc_no=acc_no
        self.balance=balance
    def deposit(self,amount):
        self.balance+=amount
        print('Amount Deposited:',amount)
    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance-=amount
            print('Amount withdraw:',amount)
        else:
            print('insufficient Balance')
    def display(self):
        print('Account Holder:',self.name)
        print('Account number:',self.acc_no)
        print('Balance:',self.balance)


    name=input('enter the Account holder name:')
    acc_no=int(input('enter the Account number:'))
    account= BankAccount (name,acc_no)
    while True:
        print('1. Deposit')
        print('2. withdraw')
        print('3. Display Details')
        print('4. Exit')
        choice=int(input('enter your choice:'))
        if choice==1:
            amt=int(input('enter the amount deposite:'))
            account.deposit(amt)
        elif choice==2:
            amt=int(input('enter the amount withdraw:'))
            account.withdraw(amt)
        elif choice==3:
            account.display()
        elif choice==4:
            print('Thankyou for using Banking system')
        else:
            print('Invalid choice')


