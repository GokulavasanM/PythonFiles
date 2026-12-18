import calculation
import threading
import time

def task1():
    for i in range(5):
        print("Task 1 -",i)
        time.sleep(1)
    print(calculation.add(10,20))
def task2():
    for i in range(5):
        print("Task 2 -",i)
        time.sleep(3)
    print(calculation.add(20, 20))
t1= threading.Thread(target=task1)
t2= threading.Thread(target=task2)
t1.start()
t2.start()

t1.join()
t2.join()

print("thread 1 finished")
print("thread 2 finished")
