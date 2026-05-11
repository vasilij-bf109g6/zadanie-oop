class Animal:
    def make_sound(self):
        return "Some animal sound"

    def move(self):
        return "moves"


class Dog(Animal):
    def make_sound(self):
        return "Woof! Woof!"

    def move(self):
        return "runs"


class Cat(Animal):
    def make_sound(self):
        return "Meow!"

    def move(self):
        return "walks silently"


class Cow(Animal):
    def make_sound(self):
        return "Moo!"

    def move(self):
        return "walks slowly"


animals = [Dog(), Cat(), Cow(), Animal()]
for a in animals:
    print(f"{a.make_sound()} → {a.move()}")

# вывод
# Woof! Woof! → runs
# Meow! → walks silently
# Moo! → walks slowly
# Some animal sound → moves