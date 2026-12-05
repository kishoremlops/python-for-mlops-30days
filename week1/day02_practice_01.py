inference_logs = [
    ("/predict", 86, 201),
    ("/generate", 578, 200),
    ("/predict", 253, 200),
    ("/health", 18, 200),
    ("/predict", 103, 200),
    ("/generate", 867, 200),
    ("/health", 11, 503),
    ("/generate", 809, 201),
    ("/predict", 274, 200),
    ("/classify", 167, 201),
    ("/generate", 570, 400),
    ("/predict", 103, 429),
    ("/predict", 171, 400),
    ("/health", 13, 200),
    ("/classify", 217, 200),
    ("/classify", 100, 201),
    ("/health", 16, 200),
    ("/predict", 91, 200),
    ("/embed", 50, 200),
    ("/predict", 177, 201),
]


failed_request = [ req for req in inference_logs if req[2] >= 400 ]
print(f"Failed inferece requests : {failed_request}")

# also the same as above , with unpacking 
failed_request_unpack = [ (endpoint,latency,status) for endpoint,latency,status in inference_logs if status >= 400 ]
print(f"Failed inferece requests : {failed_request_unpack}")

healthy_predict_count = sum( 1 for endpoint,latency,status in inference_logs if endpoint == "/predict" and latency < 100 and status == 200 )
flagged_predict_count = sum(1 for  endpoint,latency,status in inference_logs if endpoint == "/predict" and ( latency >= 100 or status != 200 ) )

print(f"Count of healthy predict APIs {healthy_predict_count}")
print(f"Count of Flagged predict APIs {flagged_predict_count}")

# same as above 
labels = [
    "healthy" if latency < 100 and status == 200 else "flagged" for endpoint,latency,status in inference_logs 
     if endpoint == '/predict'
]

print(f"Short version : Count of healthy predict APIs {labels.count("healthy")}")
print(f"Short version : Count of Flagged predict APIs {labels.count("flagged")}")

# using dictrionaries 

