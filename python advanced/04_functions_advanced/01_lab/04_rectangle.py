def rectangle(length: int, width: int) -> str:
    if not all(isinstance(el, int) for el in [length, width]):
        return f"Enter valid values!"

    def area() -> str:
        area_val = length * width
        return f"Rectangle area: {area_val}"

    def perimeter() -> str:
        perimeter_val = 2 * (length + width)
        return f"\nRectangle perimeter: {perimeter_val}"

    return area() + perimeter()

print(rectangle(2, 10))