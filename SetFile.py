
numbers={1,2,3,4,1,2,3}
numbers.add(6)
numbers.remove(1)
numbers.discard(45)
print(numbers)

set1={1,2,3,4}
set2={3,4,5,6}
unionSet=set1.union(set2)
interSet=set1.intersection(set2)
diffSet=set1.difference(set2)
symSet=set1.symmetric_difference(set2)
print(unionSet)
print(interSet)
print(diffSet)
print(symSet)

for num in numbers:
    print(num)

comprensions={num*num for num in numbers}
print(comprensions )