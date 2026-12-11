"""
Functions in Python.

Todo : 

"""

# write a function to calculare average latencies from logs 

def evaluate_latency( 
        latency_ms : list[int],
        sla_threshold_ms : int = 200
) -> dict[str, int | float ] :
    """ Calculate average latency and count the SLA breaches """
    if not latency_ms : 
        return {"avg":0.0, "breaches":0}

    avg_ms = sum(latency_ms) / len(latency_ms)
    breaches_count = len([ms for ms in latency_ms if ms > sla_threshold_ms ])

    return   {"avg":{avg_ms}, "breaches":{breaches_count}}


#calling function 
metrics = evaluate_latency([85,240,110])
print(f"Metrics from function : {metrics}")
# metrics_th = evaluate_latency([85,240,110], sla_threshold = 100)  # Error TypeError: evaluate_latency() got an unexpected keyword argument 'sla_threshold'. Did you mean 'sla_threshold_ms'?
metrics_th = evaluate_latency([85,240,110], sla_threshold_ms = 100)
print(f"Metrics from function : {metrics_th}")





