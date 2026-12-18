# A Python Package for Ease-of-use Uncertainty Propagation

## Why this exists
Does a Monte Carlo simulation on different data and distrubution types and allows you to add a new class/model

## Installation
- cloning the repo
- activating environment: conda activate datf
- installing with `pip`

## Main API
From this package you can use or add:
RandomInput: any input class that would interact with sample(rng: np.random.Generator)
Distribution classes such as Constant, Normal, Poisson, Uniform, and Empirical store their parameters on initialization and draw one realization per sample call
Takes (rng, inputs, func, n_samples), repeats n_samples trials, draws one sample from each RandomInput in inputs, unpacks those draws into func(*data), and returns the collected result

## Minimal Example
Put it in a code-block to render nicely such as:

```python
from mc.propagation import Constant, Normal, propagate
rng = np.random.default_rng(42)
out = propagate(
    rng, [Constant(1.0), Normal(0.0, 1.0)], lambda a, b: a + b, 1000)