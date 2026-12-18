def lockOpen():
    pin=input("Enter your PIN: ")
    while pin=="5972":
        print("Pin is valid")
        pin=input("Enter your PIN: ")
    else:
        print("Pin is Invalid")
lockOpen()

def Game():
    status="not win"
    while status!="win":
        status=input("Enter your status: ")
    else:
        print("Game Over , you won")

Game()

def portal():
    status="old"
    while status!="new":
        status=input("Enter your status: ")
    else:
        print("link shared")
portal()