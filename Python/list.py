import threading 
balance = 1000 
def withdraw(amount): global 
balance temp = balance temp -= amount balance = temp t1 = threading.Thread(target=withdraw, args=(500,)) 
t2 = threading.Thread(target=withdraw, args=(500,)) t1.start() t2.start() t1.join() t2.join() print("Final Balance:", balance)