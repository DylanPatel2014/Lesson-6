height=float(input("Please enter your height in meters "))
weight=float(input("Please input your weight in kilograms "))
BMI=weight/(height**2)
print(BMI," is your BMI")
if BMI<= 18.4:
    print("Your BMI is",BMI," so you are underweight.")
elif BMI<= 24.9:
    print("Your BMI is ",BMI," so you are healthy.")
elif BMI<= 29.9:
    print("Your BMI is ",BMI," so you are overweight")
else:
    print("Your BMI is",BMI,"so do some exercise because you are obese")

