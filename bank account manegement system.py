class account:
    def __init__(self,username,password,balence=0):
        self.username=username
        self.password=password
        self.balence=balence
class bankmanagment():
    def __init__(self):
        self.accounts ={}
    def createaccount(self):
        username=input("enter the username:")
        password=input("enter the password:")

        if username in self.accounts:
            print("user name already exists")
        else:
            self.accounts[username]=account(username,password,0)
            print("account created sucessfully")
    def login(self):
        username=input("enter the username:")
        password=input("enter the password:")

        if username in self.accounts:
            account=self.accounts[username]
            if account.password==password:
                print(f"login sucessfully welcome ,{username}")
                return account
            else:
                print("user name is not found")
            return None
    def deposite(self,account):
        amount=float(input("enter the deposit amount:"))
        if amount>0:
            account.balence+=amount
            print(f"deposited {amount} and balence:{account.balence}")
        else:
            print("invalid amount")
        
    def withdraw(self,account):
        amount=float(input("enter the withdraw amount:"))
        if amount<account.balence:
            account.balence -=amount
            print(f"withdraw {amount} and balence:{account.balence}")
        else:
            print("insufficient funds")

    def checkbalence(self,account):
        print(f"your current balence is :{account.balence}")

    def ministatement(sef,account):
        print("mini statement")
        print(f"username:{account.username}")
        print(f"balence:{account.balence}")

    def exist(self):
        print("thanyou for using our ATM")
        exit()
bank=bankmanagment()
while True:
    print("*** welcome to sharath bank***")
    print("1.create account")
    print("2.login")
    print("3.exist")

    choice=input("enter the option:")

    if choice=='1':
        bank.createaccount()
    elif choice=='2':
        account=bank.login()
        if account:
            while True:
                print("\n*** welcome to sbi ATM***")
                print("1.deposit")
                print("2.withdraw")
                print("3.check balence")
                print("4.mini statement")
                print("5.logout")
                
                sub_choice=input("enter the choice:")

                if sub_choice=="1":
                    bank.deposite(account)
                elif sub_choice=="2":
                    bank.withdraw(account)
                elif sub_choice=="3":
                    bank.checkbalence(account)
                elif sub_choice=="4":
                    bank.ministatement(account)
                elif sub_choice=="5":
                    print("log out successfully")
                    break
                else:
                    print("invalid option please choose correct option")
        else:
            print("invalid deatials.please choose correct deatils")

    
    elif choice=='3':
        print("thankyou for visiting our bank")
        break
    
    else:
        print("invalid choice")



