import threading
import time

def do_task(worker_id, tasks):
    for t in tasks:
        print(f"Worker {worker_id} mengerjakan task {t}")
        time.sleep(1)

tasks = list(range(1, 11))

worker1 = tasks[:5]   
worker2 = tasks[5:8] 
worker3 = tasks[8:]   

t1 = threading.Thread(target=do_task, args=(1, worker1))
t2 = threading.Thread(target=do_task, args=(2, worker2))
t3 = threading.Thread(target=do_task, args=(3, worker3))

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

print("Semua task telah selesai dikerjakan ")