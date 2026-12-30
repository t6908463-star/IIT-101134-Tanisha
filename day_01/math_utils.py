import math

# Volume of Cube
def cube(side):
    return side ** 3

# Volume of Cuboid
def cuboid(length, breadth, height):
    return length * breadth * height

# Volume of Sphere
def sphere(radius):
    return (4/3) * math.pi * radius ** 3

# Volume of Cylinder
def cylinder(radius, height):
    return math.pi * radius ** 2 * height

# Volume of Cone
def cone(radius, height):
    return (1/3) * math.pi * radius ** 2 * height

# Volume of Hemisphere
def hemisphere(radius):
    return (2/3) * math.pi * radius ** 3
