import threading
import time

class MultiThreading:

    def task1(self):
        for i in range(1, 6):
            print("Task 1:", i)
            time.sleep(1)

    def task2(self):
        for i in range(1, 6):
            print("Task 2:", i)
            time.sleep(1)

    def task3(self):
        for i in range(1, 6):
            print("Task 3:", i)
            time.sleep(1)


obj = MultiThreading()

t1 = threading.Thread(target=obj.task1)
t2 = threading.Thread(target=obj.task2)
t3 = threading.Thread(target=obj.task3)

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

print("All tasks completed.")