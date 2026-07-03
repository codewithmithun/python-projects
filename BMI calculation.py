n=int(input("Enter your weight in kg:"))
h= float(input("Enter your height in m:"))
BMI= n/(h*2)
print(f"Your BMI is {BMI:.2f}")
if BMI<18.5:
  print("Category = Underweight")
elif BMI>=18.5 and BMI<=24.9:
  print("Category = Healthy")
elif BMI>=25 and BMI<=29.9:
  print("Category = Overweight")
else:
  print("Category = Obese")  