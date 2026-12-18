import copy as c

numbers=[1,2,[3,4],5,6]
print(numbers[2][0])

numberCopy= c.deepcopy(numbers)
numberCopy[2][0]=12
print(numberCopy)
print(numbers)