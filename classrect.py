class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth

    def perimeter(self):
        return 2 * (self.length + self.breadth)


r1 = Rectangle(10, 5)
r2 = Rectangle(8, 6)

print("Area of Rectangle 1:", r1.area())
print("Perimeter of Rectangle 1:", r1.perimeter())

print("Area of Rectangle 2:", r2.area())
print("Perimeter of Rectangle 2:", r2.perimeter())

if r1.area() > r2.area():
    print("Rectangle 1 has greater area")
elif r2.area() > r1.area():
    print("Rectangle 2 has greater area")
else:
    print("Both rectangles have equal area")
