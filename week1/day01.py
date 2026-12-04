import os
import socket
import psutil

# server = os.uname()
# hostname = os.uname().nodename
hostname =  socket.gethostname()
print(f"Unix hostanme is :  {hostname=}")

# print(f"Load average of cpu is {os.getloadavg()}")

cpu_usage = psutil.cpu_percent(interval=1)


if cpu_usage > 80.0 : 
    print(f"[CRITICAL] : {hostname} CPU is at {cpu_usage:.5f}%!")
else :
    print(f"[NORMAL] : {hostname} CPU is normal at {cpu_usage:20.5f}%")
    



