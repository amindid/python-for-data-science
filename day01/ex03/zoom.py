from load_image import ft_load
import numpy as np


def ft_zoom(path: str):
    image = ft_load(path)


def main():
    try:
        ft_zoom("../animal.jpeg")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()