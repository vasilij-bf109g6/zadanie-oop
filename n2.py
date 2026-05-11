class Thermometer:
    def __init__(self, celsius=0):
        self.__celsius = None
        self.__history = []
        self.celsius = celsius

    @property
    def celsius(self):
        return self.__celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            print("Ошибка: ниже абсолютного нуля")
            return
        self.__celsius = value
        self.__history.append(value)

    @property
    def fahrenheit(self):
        return self.__celsius * 9 / 5 + 32

    def get_history(self):
        return list(self.__history)


t = Thermometer(25)

print(t.celsius)
print(t.fahrenheit)

t.celsius = 30
print(f"celsius={t.celsius}, fahrenheit={t.fahrenheit}, история {t.get_history()}")

t.celsius = -300
print(f"значение {t.celsius}")


print(t.get_history())

hist = t.get_history()
hist.append(999)
print(t.get_history())

# output

# 25
# 77.0
# celsius=30, fahrenheit=86.0, история [25, 30]
# Ошибка: ниже абсолютного нуля
# значение 30
# [25, 30]
# [25, 30]