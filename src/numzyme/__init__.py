"""
Differentiate Numba-compiled functions with Enzyme.

This package makes a pure-math Python function (optionally annotated with
:mod:`numzyme.types`) differentiable by compiling it with Numba,
synthesising an Enzyme driver for it with :mod:`llvmlite`, and running
the standalone Enzyme LLVM pass over the result. Both reverse-mode
gradients and forward-mode Jacobian-vector products are supported.

See Also
--------
numzyme.core.grad : Reverse-mode gradient of a function.
numzyme.core.jvp : Forward-mode Jacobian-vector product of a function.
numzyme.core.differentiable : Decorator exposing ``.grad``/``.jvp``.

Examples
--------
>>> import math
>>> from numzyme import differentiable
>>> from numzyme.types import Float64
>>> @differentiable
... def f(x: Float64, y: Float64) -> Float64:
...     return math.sin(x) * y
>>> f(1.0, 2.0)  # doctest: +SKIP
1.682941969615793
>>> f.grad(1.0, 2.0)  # doctest: +SKIP
(1.0806046117362795, 0.8414709848078965)
"""

from importlib.metadata import version

from numzyme.core import (
    Differentiable,
    differentiable,
    grad,
    jacfwd,
    jacrev,
    jvp,
    vjp,
)

__version__ = version("numzyme")

__all__ = [
    "Differentiable",
    "differentiable",
    "grad",
    "jacfwd",
    "jacrev",
    "jvp",
    "vjp",
]
