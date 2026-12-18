numbersList=[1,2,3,4,5,6,7,8,10,9]
numberTuple= tuple(numbersList)
print(numbersList)
print(max(numberTuple))
print(min(numberTuple))
print(sum(numberTuple))
print(sorted(numberTuple))

NamesTuple=("luffy","zoro","sanji")
NewNameTuple=("loki","shanks","mihawk")
Addtuples= NamesTuple +NewNameTuple
print(NamesTuple)
print(Addtuples)


demo = ("luffy")*4
print(demo)

print("luffy" in Addtuples)

print(len(Addtuples))



id=101
name="Vasan"
location="chennai"
employee= id, name, location
empid , empname , emploc = employee
print(empid)
print(empname)
print(emploc)