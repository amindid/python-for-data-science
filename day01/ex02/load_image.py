import numpy as np
from PIL import Image

def ft_load(path: str) -> list:
    image = Image.open(path)
    ar = np.array(image)
    print(f"The shape of image is: {ar.shape}")
    return ar.tolist()


def main():
    ft_load("../landscape.jpg")


if __name__ == "__main__":
    main()