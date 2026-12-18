class Normal:
    """Class for Normal distribution
    """
    def __init__(self, mean: float, std: float) -> None:
        # store mean and std as attributes
        self.mean = mean 
        self.std = std

    def sample(self, rng: np.random.Generator) -> float:
        # draw random numbers using the provided mean and std by calling the `sample` method
        return rng.normal(self.mean, self.std)
    
class Poisson:
    """Class for Poisson distribution
    """
    def __init__(self, lam: float) -> None:
        # store mean as attributes
        self.lam = lambda

    def sample(self, rng: np.random.Generator) -> float:
        return rng.poisson(self.mean)

class Uniform:
    """Class for Uniform distribution
    """
    def __init__(self, low: float,high: float) -> None:
        # storing the low and high values as attributes
        self.low= low 
        self.high = high

    def sample(self, rng: np.random.Generator) -> float:
        return rng.unifom(self.low, self.high)
    