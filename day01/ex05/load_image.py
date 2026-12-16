import numpy as np
from PIL import Image


def ft_load(path: str) -> np.ndarray:
    """loads and return the image"""
    if not isinstance(path, str):
        raise ValueError("path argument must be a string")
    image = Image.open(path)
    ar = np.array(image)
    return ar
