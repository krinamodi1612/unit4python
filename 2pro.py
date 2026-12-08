class Temperature:

    def __init__(self, celsius):
        self.celsius = celsius

    def convert(self):
        fahrenheit = (self.celsius * 9/5) + 32
        print("Temperature in Fahrenheit:", fahrenheit)

    @classmethod
    def display(cls):
        print("Measurement Unit: Celsius")

    @staticmethod
    def below_freezing(temp):
        if temp < 0:
            print("Temperature is below Freezing Point")
        else:
            print("Temperature is above Freezing Point")

c = float(input("Enter temperature in Celsius: "))

t = Temperature(c)
t.convert()

Temperature.display()
Temperature.below_freezing(c)