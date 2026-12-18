#coding1
def fileHandling():
    file=open("test.txt","r")
    result=file.readlines()
    message=""
    for i in result:
        if "luffy" in i:
            message="yes"
        else:
            message="no"
            break
    print(message)
fileHandling()


#coding2

def skills():
    file=open("skills.txt","a")
    enter=input("Enter the skill:")
    while enter!="":
        file.write(enter + "\n")
        enter = input("Enter your skill: ")
    else:
        print("skills ended")



# skills()
