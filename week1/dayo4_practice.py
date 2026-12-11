"""
Practice branches , loops and enumeratess 

"""

# if elif 
accuracy = 0.91
p99_latency_ms = 140

if accuracy >= 0.90 and p99_latency_ms <= 100:
    decision = "PROMOTE_TO_PROD"
elif accuracy >= 0.90 and p99_latency_ms <= 200:
    decision = "DEPLOY_CANARY"  # Accurate, but monitor latency closely
else:
    decision = "REJECT_MODEL"

print(f"Gate result: {decision}")

