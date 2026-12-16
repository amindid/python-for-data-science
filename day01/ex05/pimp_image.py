from load_image import ft_load
import numpy as np
from typing import TypeAlias
import matplotlib.pyplot as plt


array: TypeAlias = np.ndarray


def ft_invert(array) -> array:
    """Apply the invert filter by reversing each pixel's color values."""
    inverted = 255 - array
    return inverted


def ft_red(array) -> array:
    """Apply the red filter by setting green and blue to zero."""
    red = array.copy()
    red[:, :, 1] = 0
    red[:, :, 2] = 0
    return red


def ft_green(array) -> array:
    """Apply the geen filter by setting red and blue to zero."""
    green = array.copy()
    green[:, :, 0] = 0
    green[:, :, 2] = 0
    return green


def ft_blue(array) -> array:
    """Apply the blue filter by setting red and green to zero."""
    blue = array.copy()
    blue[:, :, 0] = 0
    blue[:, :, 1] = 0
    return blue


def ft_grey(array) -> array:
    """Apply the grey filter by averaging the RGB channels."""
    grey = array.copy()
    grey[:, :, :] = array.sum(axis=2, keepdims=True) / 3
    return grey


def main():
    try:
        array = ft_load("../landscape.jpg")
        print(f"The shape of image is: {array.shape}")
        print(array)

        plt.figure(figsize=(10, 9))
        plt.subplot(3, 2, 1, frameon=False, xticks=[], yticks=[])
        plt.imshow(array)
        plt.title("Original")

        plt.subplot(3, 2, 2, frameon=False, xticks=[], yticks=[])
        plt.imshow(ft_invert(array))
        plt.title("invert")

        plt.subplot(3, 2, 3, frameon=False, xticks=[], yticks=[])
        plt.imshow(ft_red(array))
        plt.title("red")

        plt.subplot(3, 2, 4, frameon=False, xticks=[], yticks=[])
        plt.imshow(ft_green(array))
        plt.title("green")

        plt.subplot(3, 2, 5, frameon=False, xticks=[], yticks=[])
        plt.imshow(ft_blue(array))
        plt.title("blue")

        plt.subplot(3, 2, 6, frameon=False, xticks=[], yticks=[])
        plt.imshow(ft_grey(array))
        plt.title("grey")

        print(ft_invert.__doc__)
        print(ft_red.__doc__)
        print(ft_green.__doc__)
        print(ft_blue.__doc__)
        print(ft_grey.__doc__)

        plt.subplots_adjust(wspace=0.3, hspace=0.4)
        plt.show()
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
