from flask import Flask, render_template, request

app = Flask(__name__)

class BMI:
    def __init__(self, name, weight, height):
        self.name = name
        self.weight = weight
        self.height = height

    def calculate_bmi(self):
        bmi = self.weight / (self.height ** 2)
        return bmi

    def categorize_bmi(self):
        bmi = self.calculate_bmi()
        if bmi < 18.5:
            return f"{self.name}, your BMI is {bmi:.2f} — You are Underweight."
        elif 18.5 <= bmi <= 24.9:
            return f"{self.name}, your BMI is {bmi:.2f} — You are Normal weight."
        elif 25.0 <= bmi <= 30.9:
            return f"{self.name}, your BMI is {bmi:.2f} — You are Overweight."
        else:
            return f"{self.name}, your BMI is {bmi:.2f} — You are Obese."

@app.route('/', methods=['GET', 'POST'])
def bmi_form():
    result = None
    if request.method == 'POST':
        name = request.form['name']
        weight = float(request.form['weight'])
        height = float(request.form['height'])

        bmi = BMI(name, weight, height)
        result = bmi.categorize_bmi()

    return render_template('bmi.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
