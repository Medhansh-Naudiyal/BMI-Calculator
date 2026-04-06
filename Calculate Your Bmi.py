print('''======Welcome to the BMI Calculator======
        ''')
users_weight = float(input("Please Enter your weight in Kgs: "))
users_height = float(input("Please Enter your height in Metres: "))
bmi = users_weight / (users_height*users_height)

if bmi <= 18.5:
    print(f"Your bmi is {round(bmi, 2)} and you are underweight")
elif bmi <= 24.9:
    print(f"Your bmi is {round(bmi, 2)} and you are normal")
elif bmi <= 29.9:
    print(f"Your bmi is {round(bmi, 2)} and you are overweight")
else:
    print(f"Your bmi is {round(bmi, 2)} and you are obese")   

input("Press enter to exit")