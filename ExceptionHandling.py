#coding1
def div():
    a=int(input("enter a number:"))
    b=int(input("enter another number:"))
    print(a/b)

try:
    div()
except ZeroDivisionError:
    print("not division by zero")
except Exception as e:
    print(e)
finally:
    print("code executed")

#coding2

def Name():
    name="vasan"
try:
    # Name()
    print(vasan)
except NameError:
    print("not a name")
except Exception as e:
    print(e)
finally:
    print("code executed")