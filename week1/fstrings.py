
""" This file depicts the fstring examples """

myfloat = 23.19

print(f"The float value mapping {myfloat=:.1f}")    # vars in debug 
# output : The float value myfloat=23.2

print(f"The float value mapping {myfloat:.1f}")
# output : The float value mapping 23.2

print(f"The float value mapping {myfloat:.2f}")
# output : The float value mapping 23.19

print(f"The float value with paddings {myfloat:x<10.2f}")
# output : The float value with paddings 23.19xxxxx

print(f"The float value with paddings {myfloat:x^10.2f}")
# output : The float value with paddings xx23.19xxx

print(f"The float value with paddings {1000:,}")
# output : The int value with thousands 1,000

print(f"The float value with paddings {1000=:,}")
# output : The int value with thousands 1000=1,000

print(f"The float value with paddings {1000.0=:,.2f}")
# output : The int value with thousands 1000=1,000


env = "prod"
run_id = 42
loss = 0.045678

artifact_path = f"/var/mlops/{env}/models/model_run_{run_id:04d}_loss_{loss:.3f}.joblib"
print(artifact_path)
# Output: /var/mlops/prod/models/model_run_0042_loss_0.046.joblib



