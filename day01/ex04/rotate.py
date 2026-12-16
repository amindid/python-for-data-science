from load_image import ft_load
import matplotlib.pyplot as plt
import numpy as np


def ft_rotate(path: str):
    """apply the transpose to the image"""
    image = ft_load(path)
    image = image[100:500, 450:850, 0:1]
    rows, cols = image.shape[:2]
    rotated = np.empty((rows, cols), dtype=int)
    for i in range(rows):
        for j in range(cols):
            rotated[j, i] = image[i, j, 0]
    print(f"The shape of image is: {image.shape}")
    print(image)
    print(f"New shape after Transpose: {rotated.shape}")
    print(rotated)
    plt.imshow(rotated, cmap="gray")
    plt.show()


def main():
    try:
        ft_rotate("../animal.jpeg")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
