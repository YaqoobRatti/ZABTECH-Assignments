#running multiple tasks
import threading 
#time start sleep end
import time

class Process:
    #def creates functions
    def __init__(self, pid, arrival, burst, priority=0): #self stores name of bojects
        self.pid = pid  
        self.arrival = arrival
        self.burst = burst
        self.priority = priority
        self.remaining = burst
        self.waiting = 0
        self.turnaround = 0          
    
def thread_work(name):
        print(f"Thread {name} started")
        time.sleep(1)
        print(f"Thread {name} Over")

def multithreading_demo():
      t1 = threading.Thread(target=thread_work, args=("A",))
      t2 = threading.Thread(target=thread_work, args=("B",))
      t1.start()
      t2.start()
      t1.join()
      t2.join()
      print("Both are completed now")

if __name__ == "__main__":
    multithreading_demo()      

#now for fcfs
def fcfs(processes):
     processes.sort(key=lambda p: p.arrival)
     time = 0
     print("\n--- FCFS ---")
     for p in processes:
          if time < p.arrival:
               time = p.arrival
     p.turnaround = (time + p.burst) - p.arrival
     p.waiting = p.turnaround - p.burst
     time += p.burst
     print(f"P{p.pid}: Wait{p.waiting}, TAT={p.turnaround}")

#now for sjf
def sjf(processes):
     time = 0
     remaining = processes.copy()
     print("\n--- SJF ---")
     while remaining:
          available = [p for p in remaining if p.arrival <= time]
          if not available:
               time += 1
               continue
          current = min(available, key=lambda p: p.burst)
          time =+ current.burst
          current.turnaround = time - current.arrival
          current.waiting = current.turnaroud - current.burst
          print(f"p{current.pid}: Wait={current.waiting}, Tat={current.turnaround}")
          
