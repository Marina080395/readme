import math


def square(side):

    area = side ** 2

    if type(side) is float:
        area = math.ceil(area)

    return area


if __name__ == "__main__":
    side = float(input("Введите длину стороны квадрата: "))
    result = square(side)
    print(f"Площадь квадрата со стороной {side} равна {result}.")
