import math

def calculate_volume_of_sphere(radius):
    """Calculate the volume of a sphere given its radius."""
    return (4/3) * math.pi * (radius ** 3)


radius1 = 30
volume1 = calculate_volume_of_sphere(radius1)
print(f"The area of circle with radius {radius1} is: {volume1}")

radius2 = 40
volume2 = calculate_volume_of_sphere(radius2)
print(f"The area of circle with radius {radius2} is: {volume2}")