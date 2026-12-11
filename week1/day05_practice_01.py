"""
Never use Mutalbe defaults in the fuction definition

Todo : 
why we should not use Mutable defaults ? 
Default lists/dicts are created once when the function is defined 
and shared across all future calls—causing subtle data leaks between runs.

"""

# Bad code using Mutable defaults 

def bad_register (model : str , registry : list[str] = [] ) -> list[str] :
    registry.append(model)
    return registry

# Good, create a fresh list inside the function where None is passed 
def good_registry ( model : str, registry : list[str] | None = None ) :
    if registry is None : 
        registry = []
    registry.append(model)
    return registry

# registry_list = good_registry("supervising_learning")  # valid working 
registry_list = good_registry("supervising_learning", None ) # valid working 
good_registry("unsupervisor_learning" ,registry_list)  
print(f"registry details : {registry_list}")
