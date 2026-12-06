import math

angle_deg = float(input("Enter the angle in degrees: "))
angle_rad = math.radians(angle_deg)

sin_val = math.sin(angle_rad)
cos_val = math.cos(angle_rad)
tan_val = math.tan(angle_rad)

print(f"Trigonometric values for {angle_deg}°:")
print(f"sin({angle_deg}°) = {round(sin_val, 4)}")
print(f"cos({angle_deg}°) = {round(cos_val, 4)}")

if round(cos_val, 10) == 0:
    print(f"tan({angle_deg}°) = Undefined")
else:
    print(f"tan({angle_deg}°) = {round(tan_val, 4)}")