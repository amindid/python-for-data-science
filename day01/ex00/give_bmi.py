def give_bmi(
        height: list[int | float],
        weight: list[int | float]
        ) -> list[int | float]:
    """calculate BMI values."""
    if any(h == 0 for h in height):
        raise ValueError("height must be greater than 0.")
    return [w / (h ** 2) for w, h in zip(weight, height)]


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """check each BMI value if it's grater that limit"""
    return [num > limit for num in bmi]


def main():
    height = [2.71, 1.15]
    weight = [165.3, 38.4]
    try:
        bmi = give_bmi(height, weight)
        print(bmi, type(bmi))
        print(apply_limit(bmi, 26))
    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
