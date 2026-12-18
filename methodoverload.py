
#Coding1

class total_and_average:
    def __init__(self,s1=0,s2=0,s3=0,s4=0,s5=0,s6=0,s7=0):
        self.sub1 = s1
        self.sub2 = s2
        self.sub3 = s3
        self.sub4 = s4
        self.sub5 = s5
        self.sub6 = s6
        self.sub7 = s7

    def sum(self):
        self.total_sub=+self.sub1+self.sub2+self.sub3+self.sub4+self.sub5+self.sub6
        print("total :",self.total_sub)
    def average(self):
        print("average :",self.total_sub/7)

cal=total_and_average(100,19,39,78)
cal.sum()
cal.average()


#Coding2

class Demo:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def sum(self):
        total=self.a+self.b
        print("sum :",total)
D=Demo(10,20)
D.sum()