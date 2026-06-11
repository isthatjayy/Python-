class calc:

    def __init__(self):
        self.num1 = int(input("Enter first number: "))
        self.num2 = int(input("Enter second number: "))

    def add(self):
        return self.num1 + self.num2

    def sub(self):
        return self.num1 - self.num2

    def mul(self):
        return self.num1 * self.num2

    def div(self):
        return self.num1 / self.num2

myobj = calc()

print("add is =", myobj.add())
print("sub is =", myobj.sub())
print("mul is =", myobj.mul())
print("div is =", myobj.div())