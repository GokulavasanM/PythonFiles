
#Coding1

class ATM:
    def transaction(self):
        print("transaction")
class UPI:
    def transaction(self):
        print("UPI transaction")
class CARD:
    def transaction(self):
        print("CARD transaction")

card=UPI()
card.transaction()

#Coding2

class shape:
    def area_calculation(self):
        print("area calculation")

class circle(shape):
    def area_calculation(self):
        r =20
        print("circle calculation :",3.14*r*r)
class rectangle(shape):
    def area_calculation(self):
        l = 15
        b = 10
        print("rectangle calculation :",l*b)
class square(shape):
    def area_calculation(self):
        a=10
        print("square calculation :",a*4)

sq=square()
sq.area_calculation()
