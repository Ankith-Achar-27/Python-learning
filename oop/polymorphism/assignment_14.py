### Assignment 14: Polymorphism with Multiple Inheritance

# Create a class named `Flyer` with a method `fly`.
# Create a class named `Swimmer` with a method `swim`.
# Create a class named `Superhero` that inherits from both `Flyer` and `Swimmer`
# and overrides both methods.
# Create an object of the `Superhero` class and call both methods.


# Parent class 1
class Flyer:
    def fly(self):
        print("Flying in the sky")


# Parent class 2
class Swimmer:
    def swim(self):
        print("Swimming in the water")


# child class (Multiple Inheritance)
class Superhero(Flyer, Swimmer):

    # Method overriding
    def fly(self):
        print("Superhero is flying at high speed!")

    def swim(self):
        print("Superhero is swimming underwater!")



hero = Superhero()


hero.fly()
hero.swim()
