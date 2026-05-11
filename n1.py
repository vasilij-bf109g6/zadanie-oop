class BankAccount:
    def __init__(self, owner, balance, pin):
        self.__owner = owner
        self.__balance = balance
        self.__pin = pin

    def __validate_pin(self, pin):
        return self.__pin == pin

    def __is_positive(self, amount):
        return amount > 0

    def deposit(self, amount, pin):
        if not self.__validate_pin(pin):
            return "Неверный пин-код"
        if not self.__is_positive(amount):
            return "Сумма должна быть положительной"
        self.__balance += amount
        return f"Пополнено на {amount}. Новый баланс: {self.__balance}"

    def withdraw(self, amount, pin):
        if not self.__validate_pin(pin):
            return "Неверный пин-код"
        if not self.__is_positive(amount):
            return "Сумма должна быть положительной"
        if amount > self.__balance:
            return "Недостаточно средств"
        self.__balance -= amount
        return f"Снято {amount}. Остаток: {self.__balance}"

    def get_balance(self, pin):
        if not self.__validate_pin(pin):
            return "Неверный пин-код"
        return self.__balance


acc = BankAccount("Иван", 1000, "1234")

# 2
print(acc.deposit(500, "1234"))

# 3
print(acc.withdraw(200, "1234"))

# 4
print(acc.get_balance("1234"))

# 5
print(acc.deposit(100, "0000"))

# 6
print(acc.withdraw(500, "1111"))

# 7
print(acc.deposit(-50, "1234"))

# 8
print(acc.withdraw(2000, "1234"))

# output

# Пополнено на 500. Новый баланс: 1500
# Снято 200. Остаток: 1300
# 1300
# Неверный пин-код
# Неверный пин-код
# Сумма должна быть положительной
# Недостаточно средств