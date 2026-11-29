import numpy as np
from configuracion import SEMILLA


def crear_generador() -> np.random.Generator:
    return np.random.default_rng(SEMILLA)
