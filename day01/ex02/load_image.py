import numpy as np
from PIL import Image


def ft_load(path: str) -> np.ndarray:
    """loads the image ans print it's data"""
    if not isinstance(path, str):
        raise ValueError("path argument must be a string")
    image = Image.open(path)
    ar = np.array(image)
    print(f"The shape of image is: {ar.shape}")
    return ar


def main():
    try:
        print(ft_load("../landscape.jpg"))
    except (OSError, TypeError, ValueError) as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
