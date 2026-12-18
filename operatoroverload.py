#coding1

class Add:
    def __init__(self,cart_price):
        self.cart_price=cart_price
    def __add__(self, other:{}):
        return self.cart_price+other.cart_price
oldcart_price=Add(100)
Newcart_price=Add(200)
print(oldcart_price+Newcart_price)
