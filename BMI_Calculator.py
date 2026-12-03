# BMI Calculator - Oasis Infobyte Task 2
# Created by Alina - CSi619 Internship

def calculate_bmi(weight, height):
    bmi = weight / (height ** 2)
    return bmi

def get_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"

print("=== BMI Calculator ===")

try:
    weight = float(input("Enter your weight in kg: "))
    height = float(input("Enter your height in meters: "))

    if weight <= 0 or height <= 0:
        print("Error: Weight and height must be positive numbers.")
    else:
        bmi = calculate_bmi(weight, height)
        category = get_category(bmi)
        print(f"\nYour BMI is: {bmi:.2f}")
        print(f"Category: {category}")

except ValueError:
    print("Error: Please enter numbers only.")
    
