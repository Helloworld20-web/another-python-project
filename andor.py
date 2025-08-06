x = int(input("Type in a number for x: "))
y = int(input("Type in a number for y: "))
z = int(input("Type in a number for z: "))
u = int(input("Type in a number for u: "))
c = int(input("Type in a number for c: "))
v = int(input("Type in a number for v: "))

if x == y and x == z:
    print("x, y and z are equal")

else:
    print("x, y and z are not equal")

if y == u or x == c or z == v:
    print("u, c and v are equal to x, y and z")

else:
    print("u, c and v are not equal to x, y and z")