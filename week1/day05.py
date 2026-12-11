"""
Write a typed function
calculate_error_rate(total: int, errors:
int) -> float handling zero-division.

Write a typed function
calculate_error_rate(total: int, errors:
int) -> float handling zero-division.

• Handle zero-division safely: if total <= 0, return 0.0.
• Also guard against invalid inputs (e.g., if errors < 0 or errors > total, raise a ValueError("Invalid error count")).
• Return the error percentage rounded to 2 decimal places (e.g., 4 errors out of 20 logs -> 20.0).

--
Modularize Day 4's Log Summary: Write a second typed function:

def summarize_logs(logs: list[str], alert_threshold_pct: float = 15.0) -> dict[str, int | float | str]:

• Count total logs and "ERROR" logs.
• Call calculate_error_rate(total, errors) inside summarize_logs.
• Return a summary dictionary containing "total", "errors", "error_rate_pct", and "status"
 ("CRITICAL" if error_rate_pct >= alert_threshold_pct else "HEALTHY").

Additional info : 
In Python, len(parts := line.split()) uses the walrus operator (:=) to split a string, 
save the resulting list into the variable parts, and immediately pass that list to len()—all in a single expression.

"""



def calculate_error_rate(total : int, errors : int ) -> float : 
    if total <= 0 :
        return 0.0
    if errors < 0 or errors > total : 
        raise ValueError(f"Invalid Error count : {errors=}")
    return round((errors * 100) / total, 2) 

def summarize_logs(logs : list[str], alert_threshold_pct: float = 15.0 ) -> dict[str,int | float | str ] : 
    total_logs = len(logs)
    # error_logs = sum( 1 for line in logs if line.split()[2] == 'ERROR') # its working but to handle emply lines and indexerror issues
    # error_logs = sum(1 for line in logs if len(parts := line.split()) >= 3 and parts[2] == "ERROR")
    error_logs = sum(
    1 for line in logs if len(line.split()) >= 3 and line.split()[2] == "ERROR"
    )
    

    error_rate_pct = calculate_error_rate(total_logs,error_logs)
    status = "CRITICAL" if error_rate_pct >= alert_threshold_pct else "HEALTHY" 
    return {"total":total_logs, "errors": error_logs , "error_rate_pct":error_rate_pct , "status" : status  }


if __name__ == "__main__" : 
     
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


    summary = summarize_logs(server_logs)

    print(f"Log summary : {summary}")

    print(calculate_error_rate(0,0))
    