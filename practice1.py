from datetime import datetime
import time

while True:
    now = datetime.now()
    print(f"{now.hour:02}:{now.minute:02}:{now.second:02}.{now.microsecond:06}", end='\r')
    time.sleep(0.1)