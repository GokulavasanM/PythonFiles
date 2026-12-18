#login method
def pageLogin(UserLogin="",UserPassword=0,DownloadPass=0,Viewpass=0):
    if UserLogin =="vasan" and UserPassword ==5972:
        print("Login Successful")
    elif DownloadPass ==2795:
        print("Download Successful")
    elif Viewpass ==0000:
        print("View Successful")
    else:
        print("Login Failed")
Checking=pageLogin(UserLogin="vasan",UserPassword=5972,DownloadPass=2795,Viewpass=0000)
print(Checking)


#Args method:
def add(*args):
    print(sum(args))
add(1,2,3,4,5)

def Student(**kwargs):
    print(kwargs)
Student(sName="vasan",sId=10,sLocation="chennai")

#lambda method:

add = lambda *args:print( sum(args))
add(1,2,3,4,5)

print((lambda *args:sum(args))(1,2))