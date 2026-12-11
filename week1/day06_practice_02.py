"""
This script is for os and sys modules 
"""

import os
import sys 


# 1. Readying environment varialbes safely

model_env = os.getenv("MODEL_ENV","dev")
cpu_count = os.cpu_count()

# 2 command line argument, ( identical to the C arg[0] , arg[1] and etc )
# Running pythong script.py /var/log/syslog , sys-argv is [ 'script.py','/var/log/syslog']

if len(sys.argv) < 2  :
    print(f"Usage : python {__file__.split('/')[-1]} <threshold>", file=sys.stderr)
    sys.exit(1)

# sys.exit(0) signal success 
print(f"Running in {model_env} with {cpu_count} CPUs ")