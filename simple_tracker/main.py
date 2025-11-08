import time
from simple_tracker.tracker import Tracker
#............
def read_file(path):
    with open(path, "r") as f:
        interval = f.read()
    interval = interval.split("=")[-1]
    return float(interval)

if __name__ == "__main__":
    path = "config/config.txt"
    interval = read_file(path)

    tracker = Tracker()
    print(interval)
    while True:
        tracker.increment()       
        print(tracker)             
        tracker.save_to_file()     
        time.sleep(interval) 
