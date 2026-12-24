### Assignment 11: Polymorphism with Operator Overloading

# Create a class named `Vector` with attributes `x` and `y`.
# Overload the `+` operator to add two `Vector` objects.
# Create objects of the class and test the operator overloading.

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented

        return Vector(self.x + other.x, self.y + other.y)
    def __repr__(self):
        return f"({self.x}, {self.y})"

v1 = Vector(100, 200)
v2 = Vector(250, 600)

print(f"Vector 1: ({v1.x}, {v1.y})")
print(f"Vector 2: ({v2.x}, {v2.y})")

print(f"Addition: {v1 + v2}")