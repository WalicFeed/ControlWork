from abc import ABC, abstractmethod

class Person:
    def __init__(self, name):
        self.name = name
        self.__age = 0
    @property
    def age(self):
        return self.__age
    @age.setter
    def age(self, new_age):
        if new_age > 0:
            self.__age = new_age
        else:
            raise ValueError("Age must be greater than 0")

p = Person("name")
p.age = 35
print(p.age)# Вывод: 25*
try:
    p.age = -5
except ValueError as paste:
    print(paste)

class Animal:
    def __init__(self, name):
        self.name = name
    @staticmethod
    def speak():
        return "I am an animal"

class Dog(Animal):
    def __init__(self, name):
        super().__init__(name)
    @staticmethod
    def speak():
        return "Woof"

class Cat(Animal):
    def __init__(self, name):
        super().__init__(name)
    @staticmethod
    def speak():
        return "Meow"

dog=Dog("Buddy")
cat=Cat("Kitty")
print(dog.name, dog.speak())# Вывод: Buddy Woof*
print(cat.name, cat.speak())# Вывод: Kitty Meow*

class Vehicle:
    @staticmethod
    def move():
        return "Vehicle is moving"

class Car(Vehicle):
    @staticmethod
    def move():
        return "Car is driving"

class Bicycle(Vehicle):
    @staticmethod
    def move():
        return "Bicycle is pedaling"

def move(thing):
    return thing.move()

car=Car()
bike=Bicycle()
print(move(car))
print(move(bike))

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14 * self.radius ** 2

rect=Rectangle(10, 5)
circle=Circle(7)
print(rect.area())# Вывод: 55*
print(circle.area())# Вывод: ~150*