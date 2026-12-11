class calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b==0:
            return "Error: CANNOT DIVIDE BY ZERO"
        return a / b


cal= calculator()
print("Addition", cal.add(10, 10))
print("Subtraction", cal.subtract(25, 20))
print("Multiplication", cal.multiply(5, 10))
print("Division", cal.divide(21, 7))
