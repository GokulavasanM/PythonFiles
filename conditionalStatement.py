# coding1

number1= int(input("Enter a number1: "))
number2= int(input("Enter a number2: "))
number3= int(input("Enter a number3: "))
if number1 > number2 and number1 > number3:
    print("Number 1 greater than number 2 and number3")
elif number2 > number1 and number2 > number3:
    print("Number 2 greater than number 1 and number3")
else:
    print("Number 3 greater than number 1 and number3")


#coding2

sub1 = int(input("Enter a mark1: "))
sub2 = int(input("Enter a mark2: "))
sub3 = int(input("Enter a mark3: "))
if sub1<35 and sub2<35 and sub3<35:
    print("Fail")
else:
    print("Pass")


#coding3

Dresscolor = input("Enter Dress color: ")
Dresscolor = Dresscolor.lower()
if Dresscolor != "red":
    print("Buy")
else:
    print("you already have one")

