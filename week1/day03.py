"""
Day 03 : Dict and sets with mlops context 

Todo : 

"""


raw_logs = [
    # 1. Valid log
    {
        "request_id": "req_101",
        "endpoint": "/predict",
        "latency_ms": 115,
        "status_code": 200,
    },
    # 2. Malformed log (intentionally missing "latency_ms")
    {
        "request_id": "req_102",
        "endpoint": "/generate",
        "status_code": 500,
    },
    # 3. Valid log
    {
        "request_id": "req_103",
        "endpoint": "/health",
        "latency_ms": 14,
        "status_code": 200,
    },
    # 4. Duplicate retry (shares "req_101" with the first log)
    {
        "request_id": "req_101",
        "endpoint": "/predict",
        "latency_ms": 118,
        "status_code": 200,
    },
    # 5. Valid log
    {
        "request_id": "req_104",
        "endpoint": "/predict",
        "latency_ms": 240,
        "status_code": 429,
    },
]


LOOKUP_KEYS = { "request_id" , "endpoint" , "latency_ms" , "status_code"}
seen_ids = set()
summary = {}
for json_logs in raw_logs :
    request_id = json_logs.get("request_id")
    malformed_log = LOOKUP_KEYS - json_logs.keys()

    if malformed_log :
        print(f"Malformed log for request id : {request_id} , missing : {malformed_log}")
        continue 
 
    if request_id in seen_ids :
        print(f"Duplicate request id : {request_id}")
        continue

    seen_ids.add(request_id)
    endpoint = json_logs.get("endpoint")
    summary[endpoint] = summary.get(endpoint,0) + 1


print(f"Summary of inference log : {summary}")


 




