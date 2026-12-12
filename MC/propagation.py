import numpy as np
from collections.abc import Callable


#I want to define a MC-simulation function which will check if the data is either "constant", "normal", "poisson" 
# or "empirical" and then generate the data randomly corresponding to the distrubution
def propagate(
    rng: np.random.Generator,
    inputs: list[tuple],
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
    data=[]
    
    for n_input in inputs:
        distrubution= n_input[0]
        
        if distrubution == "constant":
            values=np.full(n_samples,n_input[1]) 
        
        elif distrubution == "normal":
            values=rng.normal(loc=n_input[1],scale=n_input[2],size=n_samples)      
            
        elif distrubution == "poisson":
            values= rng.poisson(lam=n_input[1],size=n_samples)
        
        elif distrubution == "empirical":
            values = rng.choice(n_input[1],size=n_samples)
        
        
        elif distrubution == "uniform": #added for task 9
            low=n_input[1]
            high=n_input[2]
            
            if low > high:
                raise ValueError ("Uniform distrubution requires that low<high")
            
            else:
                values = rng.uniform(low,high, size=n_samples)
            
        else: 
            raise ValueError("Not supportede distribution-type")
        
        data.append(values)
    results= np.array([func(*sample) for sample in zip(*data)])
    return results