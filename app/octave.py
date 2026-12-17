from pathlib import Path

import numpy as np
from oct2py import Oct2Py

SCRIPTS_DIR = Path(__file__).parent / "scripts"


def run(function, *args):
    """Run an Octave/Matlab function from the scripts folder and return its result."""
    with Oct2Py() as oc:
        oc.addpath(str(SCRIPTS_DIR))
        return oc.feval(function, *args, nout=1)


def factorial(n):
    return int(run("factorial", n))


def fibonacci(n):
    return [int(x) for x in np.ravel(run("fibonacci", n))]
