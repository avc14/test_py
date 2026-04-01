import time
import threading
import random
from datetime import datetime

workers = 3
worker_threads = []
services = ["FXC", "EXP", "SPY"]
def logprint(service):
    def parse_time(t):
        s = str(t).zfill(9)
        h = int(s[0:2])
        m = int(s[2:4])
        sec = int(s[4:6])
        ms = int(s[6:9])
        return h * 3600000 + m * 60000 + sec * 1000 + ms
    while True:
        match service:
            case "FXC":
                tran_code = '21031'
            case "EXP":
                tran_code = '21051'
            case "SPY":
                tran_code = int(5001)
                tran_code = f"{tran_code:05d}"
        branch = f"{random.randint(100,6000):05d}"
        response_code = f"{random.choice([000,998,143]):03d}"
        dt_start = datetime.now()
        start_time = int(dt_start.strftime("%H%M%S") + str(dt_start.microsecond // 1000).zfill(3))
        time.sleep(random.uniform(0.01, 2))  # Sleep for 10-30 ms
        dt_end = datetime.now()
        end_time = int(dt_end.strftime("%H%M%S") + str(dt_end.microsecond // 1000).zfill(3))    
        time_diff = parse_time(end_time) - parse_time(start_time)
        log_entry = f"{service} Transaction Code {tran_code} Branch {branch} Start Time {start_time} End Time {end_time} Time Difference {time_diff} Response Code {response_code}"
        print(log_entry)
        time.sleep(4)

for num in range(workers):
    work = threading.Thread(target=logprint, args=(services[num],))
    worker_threads.append(work)
    work.start()
for thread in worker_threads:
    thread.join()