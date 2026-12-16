import numpy as np
from PIL import Image


def ft_load(path: str) -> np.ndarray:
    """loads the image and prints it's data"""
    if not isinstance(path, str):
        raise ValueError("path argument must be a string")
    image = Image.open(path)
    ar = np.array(image)
    print(f"The shape of image is: {ar.shape}")
    print(ar)
    return ar
