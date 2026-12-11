"""
writing and reading 

"""

from pathlib import Path

report_dir=Path("reports")
report_dir.mkdir(parents=True , exist_ok=True)
report_file = report_dir/"metrics.txt"


#1. writing to a file 

with open(report_file,"w",encoding="utf-8") as f:
    f.write("model=fraud-detector:v2\n")
    f.write("accuracy=0.942\n")


#Read line by line and print 

with open(report_file , "r" , encoding="utf-8") as f:
    for line in f:
        clearn_line = line.strip()
        print(clearn_line)
