#railway reservation system

import random
class train():
    def __init__(self,train_num,source,destination,seats):
        self.train_num=train_num
        self.source=source
        self.destination=destination
        self.seats=seats

    def display_info(self):
        print(f"train number:{self.train_num}")
        print(f"source:{self.source}")
        print(f"destination:{self.destination}")
        print(f"available seats:{self.seats}\n\n")

    def book_tickets(self,num_tickets):
        if num_tickets >self.seats:
            return None
        else:
            pnr_list=[]
            for i in range(num_tickets):
                pnr_list.append(random.randint(5000,10000))
            self.seats -=num_tickets
            return pnr_list
        
class Passenger:
    def __init__(self,name,age,gender,phone):
        self.name=name
        self.age=age
        self.gender=gender
        self.phone=phone

    def display_info(self):
        print(f"name:{self.name}")
        print(f"age:{self.age}")
        print(f"gender:{self.gender}")
        print(f"phone:{self.phone}")

class Ticket:
    def __init__(self,train,source,destination,passengers,pnr,):
        self.train=train
        self.source=source
        self.destination=destination
        self.passengers=passengers
        self.pnr=pnr

    def display_info(self):
        print(f"train number:{self.train.train_num}")
        print(f"source:{self.source}")
        print(f"destination:{self.destination}")
        print(f"pnr number:{self.pnr}")
        for  passenger in self.passengers:
            passenger.display_info()
        print()

class account:
    def __init__(self,username,password):
        self.username=username
        self.password=password

    def check_password(self,password):
        return self.password==password
    
accounts=[
    account("user1","password1"),
    account("user2","password2")
    ]
logged_in_account=None

while True:
    print("1.create an account")
    print("2.login")

    choice=input(" enter the the choice:")
    if choice=="1":
        username=input("enter the user name:")
        password=input("enter the password:")
        accounts.append(account(username,password))

        print("account created sucessfully\n\n")

    elif choice=="2":
        username=input("enter the user name:")
        password=input("enter the password:")
        for account in accounts:
            if account.username == username and account.check_password:
                logged_in_account =account
                break
        if logged_in_account is None:
            print("invalid user name and password")
        else:
            print(f"logged in as {logged_in_account.username} \n---available train\n\n")
            break
    else:
        print("invalid choice :")


if logged_in_account is not None:
    trains=[
        train("24123","hyderabad","chennai",100),
        train("34523","pune","bihar",200)
    ]

for train in trains:
    train.display_info()


while True:
    try:
        train_num=input("\n\n enter the train number:")
        num_tickets=int(input("enter the number of tickets: "))
                        
        if num_tickets <=0:
            raise ValueError("number of tickets shoud be greater then 0")
        for train in trains:
            if num_tickets>train.seats:
                raise ValueError("selected more tickets then available seats")
            break

        else:
            raise ValueError("invalid train number.")
        break
    except ValueError as e:
        print(f"invalid input:",{e})

train=None
for t in trains:
    if t.train_num==train_num:
        train=t
        break

if train is None:
    print(" \ntrain number:")
else:
    Passengers =[]
    for i in range(num_tickets):
        print(f"\n enter  deatiles for passenger {i+1}:")
        while True:
            try:
                name=input("\n\nname:")
                if not name:
                    raise ValueError("name cannnot be empty")
                age=int(input("age:"))
                if age <=0 or age>120:
                    raise ValueError("invalid age")
                gender=input("gender:")
                phone=input("phone number:")
                if not phone or len(phone) !=10 or not phone.isdigit():
                    raise ValueError("invalid phone number")
                passenger=Passenger(name,age,gender,phone)
                Passengers.append(passenger)
                break
            except ValueError as e:
                print(f"invalid input:{e}")

    pnr_list=train.book_tickets(num_tickets)
    if pnr_list is None:
        print("tickets not available:")
    else:
        print("\n-----booking sucessfully----\n\n your ticket deatiles: \n")

        for i in range(num_tickets):
            ticket=Ticket(train,train.source,train.destination,[Passengers[i]],pnr_list[i])
            ticket.display_info()
            print("\n ----thankyou---\n")















        

