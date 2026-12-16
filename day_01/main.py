import que4

side = float(input("Enter cube side: "))
print("Volume of cube: ",que4.cube(side))

length = float(input("Enter cuboid length: "))
breadth = float(input("Enter cuboid breadth: "))
height = float(input("Enter cuboid height: "))
print("Volume of cuboid: ",que4.cuboid(length, breadth, height))

radius = float(input("Enter sphere radius: "))
print("Volume of sphere: ",que4.sphere(radius))

radius = float(input("Enter cylinder radius: "))
height = float(input("Enter cylinder height: "))
print("Volume of cylinder: ",que4.cylinder(radius, height))

radius = float(input("Enter cone radius: "))
height = float(input("Enter cone height: "))
print("Volume of cone: ",que4.cone(radius, height))