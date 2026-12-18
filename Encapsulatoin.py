
# coding1
class Bank:
    def __init__(self, accbalance):
        self.__balance=accbalance
    def withdrawing(self,amt):
        if amt > self.__balance:
            print("You cannot withdraw more than you have")
        else:
            self.__balance = self.__balance - amt
            print(f"{amt} is withdrawing")
            print("current balance : ",self.__balance)
    def depositing(self,d):
        self.__balance = self.__balance + d
        print(f"{d} is depositing")
        print("current balance : ",self.__balance)
bankAction=Bank(101)
withdraw=int(input("Enter the amount to withdraw:"))
bankAction.withdrawing(withdraw)
deposit=int(input("Enter the amount to deposit:"))
bankAction.depositing(deposit)



#coding2
class Employee:
    def __init__(self):
        self.name=""
        self.salary=0
        self.dept=""
    def welcome(self):
        print("Welcome to the team")
class department(Employee):
    def __init__(self):
        self.bug_rating=0
        self.dev_rating=0
        super().__init__()
        self.department="Development"
    def developer_details(self):
        self.name=input("Please enter your name :")
        self.salary=int(input("Please enter your salary :"))
        print(f"Name :{self.name},Salary :{self.salary},Department :{self.department}")
class testing(Employee):
    def __init__(self):
        super().__init__()
        self.department="Testing"
    def testing_details(self):
        self.name=input("Please enter your name :")
        self.salary=int(input("Please enter your salary :"))
        print(f"Name :{self.name},Salary :{self.salary},Department :{self.department}")


dev=department()
dev.welcome()
dev.developer_details()
test=testing()
test.welcome()
test.testing_details()
