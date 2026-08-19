class Shape:

    def area(self):
        return 0

class Rectangle(Shape):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth


class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
            return 0.5 * self.base * self.height

def total_area(shapes):
    total = 0

    for shape in shapes:
        total += shape.area()

    return total


shapes = [
    Rectangle(10, 5),
    Triangle(6, 4),
    Rectangle(3, 7)
]

print(total_area(shapes))
