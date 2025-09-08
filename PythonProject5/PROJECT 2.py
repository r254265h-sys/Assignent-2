class Vehicle:
    def start(self):
        print("Vehicle is starting...")

class Car(Vehicle):
    def start(self):
        print("Car is starting with ignition key...")

class Bike(Vehicle):
    def start(self):
        print("Bike is starting with a self-start button...")

# Example usage
v = Vehicle()
v.start()

c = Car()
c.start()

b = Bike()
b.start()

#QUESTION 2

import math

class Shape:
    def calculate_area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        return math.pi * self.radius ** 2

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.width * self.height

def total_area(shape):
    return sum(shape.calculate_area() for shape in shape)

# Example usage
shapes = [Circle(5), Rectangle(4, 6), Circle(3)]
print("Total Area:", total_area(shapes))

#QUESTION 3

class Shape:
    def __init__(self):
        print("Shape initialized")

    def calculate_area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__()   # Calls Shape constructor
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.width * self.height

# Example usage
rect = Rectangle(5, 10)
print("Area of Rectangle:", rect.calculate_area())

#QUESTION 4
#Dog Class
class Dog:
    @staticmethod
    def make_sound():
        return"Woof! Woof!"

#Cat Class
class Cat:
    @staticmethod
    def make_sound():
        return "Meow!"
    # Function that works with any object that has make_sound
def process_sound(sound_object):
    print(sound_object.make_sound())

dog = Dog()
cat = Cat()

process_sound(dog)
process_sound(cat)

#QUESTION 5

from abc import ABC, abstractmethod

class FileHandler(ABC):
    @abstractmethod
    def read(self):
        pass

    @abstractmethod
    def write(self, data):
        pass

class TextFileHandler(FileHandler):
    def read(self):
        print("Reading from a text file...")

    def write(self, data):
        print(f"Writing '{data}' to a text file...")

class BinaryFileHandler(FileHandler):
    def read(self):
        print("Reading from a binary file...")

    def write(self, data):
        print(f"Writing '{data}' to a binary file...")

# Example usage
text_handler = TextFileHandler()
text_handler.read()
text_handler.write("Hello World")

binary_handler = BinaryFileHandler()
binary_handler.read()
binary_handler.write(b"101010")
