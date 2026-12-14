import numpy as np


def slice_me(family: list, start: int, end: int) -> list:
    """Take a 2D list print its shape.
    slice it using the provided indexes and return the resulting list."""
    if not isinstance(family, list):
        raise ValueError("first argument should be a list")
    if not isinstance(start, int) or not isinstance(end, int):
        raise ValueError("start and end should be int")
    if not family:
        raise ValueError("the list should not be empty.")
    try:
        ar = np.array(family)
    except ValueError as e:
        raise ValueError(e)
    print(f"My shape is : {ar.shape}")
    ar = ar[start:end]
    print(f"My new shape is : {ar.shape}")
    return ar.tolist()


def main():
    try:
        family = [[1.80, 78.4],
                  [2.15, 102.7],
                  [2.10, 98.5],
                  [1.88, 75.2]]
        print(slice_me(family, 0, 2))
        print(slice_me(family, 1, -2))
    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
