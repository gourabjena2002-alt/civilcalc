
# CivilCalc - Concrete Volume Calculator

def concrete_volume(length, width, depth):
    return length * width * depth


print("=== CivilCalc ===")
print("Concrete Volume Calculator")

length = float(input("Enter length (metres): "))
width = float(input("Enter width (metres): "))
depth = float(input("Enter depth (metres): "))

volume = concrete_volume(length, width, depth)

print("--------------------------")
print(f"Concrete Volume = {volume:.2f} m3")
print("--------------------------")
