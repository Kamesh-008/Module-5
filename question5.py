class Calculation1:
    def Summation(self, a, b):
        return a + b


class Calculation2:
    def Subtraction(self, a, b):
        return a - b


class Derived(Calculation1, Calculation2):
    def Division(self, a, b):
        if b == 0:
            return "Cannot divide by zero"
        return a / b


a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

d = Derived()

print(f"Summation   : {d.Summation(a, b)}")
print(f"Subtraction : {d.Subtraction(a, b)}")
print(f"Division    : {d.Division(a, b)}")