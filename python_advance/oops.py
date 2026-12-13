class Atm:
    pin:str
    balance:int


    def __init__(self):
        self.balance=0
        self.pin=""
        # self.menu()

    # def menu(self):
    #     num=int(input("""
    #         1.create a pin
    #         2.deposit the money
    #         3.withdraw the money
    #         4.check the balance
    #         """))

    #     if num==1:
    #             self.create_pin()
    #     elif num==2:
    #             self.deposit()
    #     elif num==3:
    #             print("withdraw the money")
    #     elif num==4:
    #             print("check the balance")
    #     else:
    #             print("bye")

    def create_pin(self):
        self.pin=input("enter the pin: ")
        print("succesfully created pin")

    def deposit(self):
        temp_pin=input("enter the pin to deposit: ")
        if temp_pin==self.pin:
            amount=int(input("enter the amount: "))
            self.balance+=amount
            print(f"your balance is {self.balance}")
        else:
            print("invalid pin")    

    def withdraw(self):
        temp_pin=input("enter the pin to withdraw: ")
        if temp_pin==self.pin:
            amount=int(input("enter the amount: "))
            if amount<=self.balance:
                self.balance-=amount
                print(f"your balance is {self.balance}")
            else:
                print("insufficient balance")
        else:
            print("invalid pin")

    def check_balance(self):
        temp_pin=input("enter the pin to check balance: ")
        if temp_pin==self.pin:
            print(f"your balance is {self.balance}")
        else:
            print("invalid pin")










