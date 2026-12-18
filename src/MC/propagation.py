import numpy as np
from collections.abc import Callable


#I want to define a MC-simulation function which will check if the data is either "constant", "normal", "poisson" 
# or "empirical" and then generate the data randomly corresponding to the distrubution
def propagate(
    rng: np.random.Generator,
    inputs: list[RandomInput],
    func: Callable,
    n_samples: int)-> np.ndarray:
    """A function which takes a distrubution type and generates a mc-simulation and the applies the data to the simulation
    
    Args:
            rng: random number generator,
            inputs: list of different tuples, can be, all starting with the name:
                - "constant", value
                - "normal", mean, std
                - "poisson", mean
                - "empirical", value, types
                - "uniform", low, high
            func: function in which we choose to combine the input values
            n_samples: number of MC samples to propagate

    Return: 
        An arrray that contains all of the propagteded results 

    Raises: 
        ValueError: if an unsupported distrubution is used
        ValueError: if the low boundary is bigger than the high boundary in uniform distribution
    """ 
    results=[]
    for i in range(n_samples):
        data=[]
        for n_input in inputs:
            sample = n_input.sample(rng)
            data.append(sample) 
        results.append(func(*data))
    return results