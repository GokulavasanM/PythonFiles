Employee={
    "Id":101,
    "Name":"luffy",
    "Location":"Nagai"
}
print(Employee)
print(Employee["Id"])
print(Employee.values())
print(Employee.keys())
print(Employee.items())
Employee["salary"]=100000
Employee["Location"]="Chennai"
print(Employee)
Employee.pop("salary")
print(Employee)

for i,j in Employee.items():
    print(i , ":" ,j)

Employees={
    "Employee1":{
        "Id":1,
        "Name":"luffy",
        "Location":"chennai"
    },
    "Employee2":{
        "Id":2,
        "Name":"zoro",
        "Location":"chennai"
    }
}
for key,value in Employees.items():
    print(key,":",value)