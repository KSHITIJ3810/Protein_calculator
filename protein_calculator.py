def protein_calculator():
    print("=== Protein Calculator ===")

    # User input
    weight = float(input("Enter your weight in kg: "))
    activity_level = input("Enter activity level (low, moderate, high): ").lower()

    # Protein multiplier based on activity
    if activity_level == "low":
        protein_per_kg = 0.8
    elif activity_level == "moderate":
        protein_per_kg = 1.2
    elif activity_level == "high":
        protein_per_kg = 1.6
    else:
        print("Invalid activity level. Using moderate by default.")
        protein_per_kg = 1.2

    # Calculate daily protein requirement
    daily_protein = weight * protein_per_kg
    print(f"\nYour daily protein requirement is: {daily_protein:.2f} grams")


if __name__ == "__main__":
    protein_calculator()
