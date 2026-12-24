### Assignment 8: Polymorphism with Inheritance

# Create a base class named `Animal` with a method `speak`.
# Create two derived classes `Dog` and `Cat` that override the `speak` method.
# Create a list of `Animal` objects and call the `speak` method on each object to demonstrate polymorphism.

# Base class
class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
        print(f"{self.name}, says hello")

# Derived class
class Dog(Animal):
    def __init__(self, name,age):
        super().__init__(name)
        self.age = age

    # method overriding
    def speak(self):
        print(f"{self.name}, says woof..!")

# Derived class
class Cat(Animal):
    def __init__(self, name,age):
        super().__init__(name)
        self.age = age

    # method overriding
    def speak(self):
        print(f"{self.name}, says meow..!")

dog1 = Dog("Gunda",20)
dog2 = Dog("Tommy",14)
cat1 = Cat("Sara",10)
cat2 = Cat("Clara",6)

animals = [dog1, dog2, cat1, cat2]

for animal in animals:
    animal.speak()