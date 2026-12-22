#multiple samples


def calculate_density(mass, volume):
    return mass / volume


def classify_density(density):
    if density > 7:
        return "HIGH"

    elif density >= 3:
        return "MEDIUM"

    else:
        return "LOW"


# Calculate density for 3 samples
for sample in range(3):

    print("\n--- Sample", sample + 1, "---")

    material = input("Enter material name: ")
    mass = float(input("Enter mass (g): "))
    volume = float(input("Enter volume (cm3): "))

    if mass <= 0 or volume <= 0:
        print("Error: Mass and volume must be positive.")

    else:
        density = calculate_density(mass, volume)

        category = classify_density(density)

        print("\nMaterial:", material)
        print(f"Density: {density:.2f} g/cm3")
        print("Density category:", category)

