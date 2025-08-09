name = input("Enter your Name: ")
weight = int(input("Enter your weight(in lbs): "))
height = int(input("Enter your height(in inches): "))
bmi =  (weight*703)/(height**2)
print(bmi)

if bmi>0:
    if (bmi<18.5):
        print(name+" You are underweight")
    elif (bmi<24.9):
        print(name+" You are in normal weight")
    elif (bmi<29.9):
        print(name+" You are overweight")
    elif (bmi<34.9):
        print(name+" You are obese")
    elif (bmi<39.9):
        print(name+"You are very obese" )
    else:
        print(name+" You are morbidly obese")
else:
    print("Enter valid input")