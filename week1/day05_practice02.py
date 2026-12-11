"""
Think of *args as collecting extra positional arguments into a tuple, and **kwargs as collecting extra key=value keyword arguments into a dict.
• Where you see them constantly in MLOps:
	1. Wrapper functions & decorators (timing how long model inference or data loading takes).
	2. Passing dynamic hyperparameters to scikit-learn or XGBoost models (RandomForestRegressor(**model_params)).

"""

# 1. *args: Accepts any number of batch accuracy scores as a tuple

def average_accuracy( *scores : float ) -> float : 
    if  not scores :
        return 0.0 
    return round(sum(scores) / len(scores), 4)


print(average_accuracy(0.91,0.94,0.89))

# 2. **kwargs: Accepts arbitrary hyperparameters as a dict

def build_training_config(model : str, **hyperparms : int | float | str ) -> dict : 
    """ Merges the required model name with the flexible hyperparameters """
    config = {"model" : model }
    config.update(hyperparms)
    return config 

cfg = build_training_config("xgboost",  n_estimators=200, max_depth=6, learning_rate=0.05)
print(f"Build config : {cfg}")




