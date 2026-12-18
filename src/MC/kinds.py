import numpy as np
from typing import Any # import a type hint that allows any kind of variable type
from collections.abc import Callable

class RandomInput:
    """Basic class for representing random variables""" 
    def sample(self, rng: np.random.Generator) -> Any:
        ... # leave unspecified - this is going to be different across different kinds of inputs
        
class Model(RandomInput): # By putting `RandomInput` in () we indicate to python that `Model` must follow its blueprint
                          # This is called "inheritance"; `Model` is now a daugther class of `RandomInput`
                          #   and we can use `RandomInput` when we type hint it. 
    def __init__(self, model: Callable[[np.random.Generator], Any]) -> None:
        self.model = model # store the function as an attribute

    def sample(self, rng: np.random.Generator) -> Any:
        return self.model(rng) # when asking for a random number, return call the provided model function

class Constant:
    """Class for constant distribution
    """
    def __init__(self, constant: float float) -> None:
        # storing the low and high values as attributes
        self.constant= constant

    def sample(self, rng: np.random.Generator) -> float:
        return self.constant
    
class Emperical:
    """Class for Emperical distribution
    """
    def __init__(self, data: np.ndarray) -> None:
        # storing the low and high values as attributes
        self.data = data

    def sample(self, rng: np.random.Generator) -> float:
        return rng.choice(self.data)

