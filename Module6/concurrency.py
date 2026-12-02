import time
import random
import datetime
import multiprocessing as mp

# 15.1 - Use multiprocessing to create three separate processes. Make each one wait a random number of seconds between zero and one, print the current time, and then exit.

def worker():
    time.sleep(random.uniform(0, 1))
    print(datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f"), flush=True)
    
if __name__ == "__main__":
    processes = [mp.Process(target=worker) for _ in range(3)]

    for process in processes:
        process.start()

    for process in processes:
        process.join()