#coding1

def NestedLoop():
    numbers=[[1,2,3,4,5,6,7,8],[90,12,1,13,1]]
    for index in range(len(numbers)):
        for nestedIndex in range(0,len(numbers[index])):
            print(numbers[index][nestedIndex])

NestedLoop()


#coding2

Marks=[98,23,6,87,100,17,82]
for i in range(len(Marks)):
    for j in range(i+1,len (Marks)):
        if Marks[i]>Marks[j]:
            temp=Marks[i]
            Marks[i]=Marks[j]
            Marks[j]=temp
print(Marks)


#coding3

Marks=[98,23,6,87,100,17,82]
for i in range(len(Marks)):
    for j in range(i-1,len (Marks)):
        if Marks[i]>Marks[j]:
            temp=Marks[i]
            Marks[i]=Marks[j]
            Marks[j]=temp
print(Marks)


#coding4

def freCheck():
        Strawhats="Strawhats is pirate group and Luffy is the captain of strawhats"
        Strawhats=Strawhats.lower().split(" ")
        count={}
        print(Strawhats)
        for word in Strawhats:
            if word in count:
                count[word]+=1
            else:
                count[word]=1
        print(count)


freCheck()