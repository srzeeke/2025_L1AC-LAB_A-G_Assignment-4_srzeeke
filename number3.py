import math

class Shape:
    def area(self, *args):
        # Method overloading using *args
        if len(args) == 1:
            # Assume it's a scale factor
            return self._calculate_area() * args[0]
        elif len(args) == 0:
            return self._calculate_area()
        else:
            raise ValueError("Too many arguments")

    def _calculate_area(self):
        raise NotImplementedError("Subclasses must implement this method")


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def _calculate_area(self):
        return math.pi * self.radius ** 2

    # Method overloading using default parameters
    def area(self, scale=1.0, unit="units"):
        base_area = super()._calculate_area()
        scaled_area = base_area * scale
        return f"{scaled_area:.2f} square {unit}"


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def _calculate_area(self):
        return self.width * self.height

    # Method overloading using *args
    def area(self, *scales):
        base_area = super()._calculate_area()
        if scales:
            total_scale = 1.0
            for scale in scales:
                total_scale *= scale
            return base_area * total_scale
        return base_area


class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def _calculate_area(self):
        return 0.5 * self.base * self.height


print("=== Shape Area Calculator with Method Overloading ===")

# Create shapes
circle = Circle(5)
rectangle = Rectangle(4, 6)
triangle = Triangle(3, 8)

# Using overloaded area methods
print("Circle areas:")
print(f"Basic area: {circle.area()}")              # No parameters
print(f"Scaled area: {circle.area(2.0)}")          # With scale
print(f"With units: {circle.area(1.0, 'meters')}") # With scale and units

print("\nRectangle areas:")
print(f"Basic area: {rectangle.area()}")           # No parameters
print(f"Scaled area: {rectangle.area(2.0)}")       # One scale factor
print(f"Double scaled: {rectangle.area(2.0, 1.5)}") # Multiple scale factors

print("\nTriangle areas:")
print(f"Basic area: {triangle.area()}")            # No parameters
print(f"Scaled area: {triangle.area(3.0)}")        # With scale factor