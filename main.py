import graphics.rectangle as rect
from graphics import circle as cir

from graphics.graphics3d.cuboid import area as cuboid_area, perimeter as cuboid_perimeter

from graphics.graphics3d.sphere import *

# Rectangle
l = 10
b = 5

print("Rectangle Area =", rect.area(l, b))
print("Rectangle Perimeter =", rect.perimeter(l, b))

# Circle
r = 7

print("\nCircle Area =", cir.area(r))
print("Circle Perimeter =", cir.perimeter(r))

# Cuboid
l = 4
b = 3
h = 2

print("\nCuboid Surface Area =", cuboid_area(l, b, h))
print("Cuboid Total Edge Length =", cuboid_perimeter(l, b, h))

# Sphere
r = 5

print("\nSphere Surface Area =", area(r))
print("Sphere Circumference =", perimeter(r))
