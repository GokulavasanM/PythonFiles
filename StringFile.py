#coding1

name=input("Enter your name: ")
place=input("Enter your place: ")
print(f'My name is {name} and I am from {place}')
print("My name is " + name + '\n and i\'m from place is ' + place)


#coding2

StringValue="     java vs python but java better fr    "
name= "gokul"
numbers="1234567890"
print(name[-1])
print(StringValue)
print(numbers[0:5:2])
print(numbers[::2])
print(numbers[::-1])
print(len(StringValue))
print(StringValue.upper())
print(StringValue.lower())
StringValue=StringValue.strip()
print(StringValue.count("java"))
print(StringValue.find("j"))
print(StringValue.title())
print(StringValue.replace("fr","For real"))


#coding3

UserName= input("Enter your name: ")
UserName=UserName.lower()
PassWord= input("Enter your password: ")
Email= input("Enter your email: ")
Email=Email.lowe()

if (UserName=="Gokul" or Email=="vasangokul@gmail.com") and PassWord=="123456789":
    print("Login Successful")
else:
    print("Login Failed invalid {} or {}".format(UserName,PassWord))





