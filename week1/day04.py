"""
This script depics usage conditionals statements, loops and enumerates 


"""

server_logs = [
    "2026-12-06 22:01:05 INFO Model fraud-detector:v2.1 loaded onto cuda:0",
    "2026-12-06 22:01:12 INFO Health check passed on /health (latency=12ms)",
    "2026-12-06 22:01:19 WARN Feature store cache miss for user_id=88412",
    "2026-12-06 22:01:25 INFO Inference batch completed: 64 records in 48ms",
    "2026-12-06 22:01:33 ERROR Timeout connecting to Redis feature store after 500ms",
    "2026-12-06 22:01:40 INFO Prediction served on /predict (status=200, latency=89ms)",
    "2026-12-06 22:01:47 WARN Latency spike detected on /predict: 245ms (threshold=200ms)",
    "2026-12-06 22:01:55 INFO Autoscaler metrics pushed to Prometheus",
    "2026-12-06 22:02:02 ERROR Schema validation failed: missing feature 'credit_score'",
    "2026-12-06 22:02:10 INFO Prediction served on /predict (status=200, latency=76ms)",
    "2026-12-06 22:02:18 WARN GPU memory utilization at 84% on cuda:0",
    "2026-12-06 22:02:26 INFO Embedding vector generated on /embed (dims=768, latency=34ms)",
    "2026-12-06 22:02:34 ERROR CUDA out of memory during batch inference (batch_size=128)",
    "2026-12-06 22:02:41 WARN Retry attempt 1/3 for downstream scoring service",
    "2026-12-06 22:02:49 INFO Prediction served on /predict (status=200, latency=95ms)",
    "2026-12-06 22:02:57 INFO Model drift check passed: PSI=0.04 (threshold=0.20)",
    "2026-12-06 22:03:05 ERROR HTTP 429 Rate limit exceeded for client_id=partner_api",
    "2026-12-06 22:03:12 INFO Health check passed on /health (latency=11ms)",
    "2026-12-06 22:03:20 WARN Slow disk I/O detected while writing audit log",
    "2026-12-06 22:03:28 INFO Checkpoint heartbeat acknowledged by orchestrator",
]

#extract log types 
# log_types = set()
# log_types = { log_line.split()[2] for log_line in server_logs }

# count each log type 
log_type_counts = {}
for log_line in server_logs : 
    log_type = log_line.split()[2]
    log_type_counts[log_type] = log_type_counts.get(log_type,0) + 1


                                                    
# print only the logs with ERROR 

error_logs = [ log_line for log_line in server_logs if log_line.split()[2] == 'ERROR' ]
for each_log_line in error_logs :
    print(f"Server Error logs : {each_log_line}")

#print the count of each log type :
print(f"Summary of server logs : ")
for log_type, count  in log_type_counts.items() :
    print(f" Log type : {log_type} , Count : {count}")

error_count = log_type_counts.get("ERROR",0)

if error_count >= 3 :
    print(f"\nCRITICAL : Error count : {error_count}")
elif error_count > 0 :
    print(f"DEGRADED : Error count : {error_count}")
else :
    print(f"HEALTHY : 0 errors ")

print()

for line_num,log_line in enumerate(server_logs,start = 1) : 
    if log_line.split()[2] == 'ERROR' : 
        print(f"[ALERT] Line {line_num}: {log_line}")


print()
 

 

