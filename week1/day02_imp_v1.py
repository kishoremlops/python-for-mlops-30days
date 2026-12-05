
""" Here  the list of inference logs created manually 

Improved inthis versin : 
1. Removed hard code values with max_latency and ok_status 
2. Removed additional list by using maths arthematic. 


Improvements Items: 
1. Try generate this data (inference_logs) using the python functions 


"""
# Latesncey = 100 and status coe = 200
MONITOR_THRESHOLD  = (100,200) 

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

# Filter the "/predict" end point from the list of tuples

predict_list = [(latency,status_code) for api,latency,status_code in inference_logs if  api == "/predict"  ]

max_latency, ok_status = MONITOR_THRESHOLD 

healthy_api_counts =  [ (latency,status_code) for latency,status_code in predict_list if latency < max_latency and status_code == ok_status ]


print(f"Count of healthy predict APIs {len(healthy_api_counts)}")
print(f"Count of Flagged predict APIs {len(predict_list) - len(healthy_api_counts)}")
