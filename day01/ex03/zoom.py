from load_image import ft_load
import matplotlib.pyplot as plt


def ft_zoom(path: str):
    """zooming the image by slicing the wanted part"""
    image = ft_load(path)
    image = image[100:500, 450:850, 0:1]
    print(f"New shape after slicing: {image.shape}")
    print(image)
    plt.imshow(image, cmap="gray")
    plt.show()


def main():
    try:
        ft_zoom("../animal.jpeg")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
