class BMI:
    def __init__(self,Name,Weight,Height):
        self.name=Name
        self.weight=Weight
        self.height=Height
    def BMI_calculator(self):
        bmi=Weight/Height**2
        print(f"Name:{self.name} \nWeight:{self.weight} \nHeight:{self.height}\nYour BMI is: {bmi:.2f}")
        return bmi
    def BMI_categoris(self):
        bmi=self.BMI_calculator()
        if bmi<18.5:
            print('You are Underweight')
        elif 18.5<=bmi<=24.9:
            print('You are Normal weight')
        elif 25.0<=bmi<=30.9:
            print('You are Overweight')
        else:
            print('You are Obese')
            
Name=input('enter you name: ')
Weight=float(input('enter your weight in kg: '))
Height=float(input('enter you height in metres: '))

bmi=BMI(Name,Weight,Height)
bmi.BMI_categoris()