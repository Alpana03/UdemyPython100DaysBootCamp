weight = 85
height = 1.85
bmi = weight/(height**2)
print(f"Your bmi is: {bmi}")
if bmi < 18.5:
    print("Underweight")
elif bmi<25:
    print("Normal weight")
else:
    print("Overweight")