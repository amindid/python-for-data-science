from load_image import ft_load
import numpy as np
from typing import TypeAlias
import matplotlib.pyplot as plt


array: TypeAlias = np.array

def ft_invert(array) -> array:
    inverted = 255 - array
    return inverted


def ft_red(array) -> array:
    red = array.copy()
    red[:, :, 1] = 0
    red[:, :, 2] = 0
    return red


def ft_green(array) -> array:
    green = array.copy()
    green[:, :, 0] = 0
    green[:, :, 2] = 0
    return green


def ft_blue(array) -> array:
    blue = array.copy()
    blue[:, :, 0] = 0
    blue[:, :, 1] = 0
    return blue


def ft_grey(array) -> array:
    grey = array[:, :, 1]
    return grey


def main():
    try:
        array = ft_load("../landscape.jpg")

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
        plt.imshow(ft_grey(array), cmap="gray")
        plt.title("grey")
        
        plt.subplots_adjust(wspace=0.3, hspace=0.4)
        plt.show()
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()