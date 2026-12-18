def GradingSystem():
    mark = int(input("Enter Mark: "))
    if mark <=100:
        if mark >90:
            print("grade A")
        elif mark >80:
            print("grade B")
        elif mark >70:
            print("grade C")
        elif mark >60:
            print("grade D")
        else:
            print("grade F")
GradingSystem()

def loop():
    for i in range(1,4):
        GradingSystem()
loop()