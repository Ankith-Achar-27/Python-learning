### Assignment 12: Abstract Properties

# Create an abstract base class named `Appliance` with an abstract property `power`.
# Create two derived classes `WashingMachine` and `Refrigerator` that implement the `power` property.
# Create objects of the derived classes and access the `power` property.


from abc import ABC, abstractmethod

# Abstract base class
class Appliance(ABC):

    @property
    @abstractmethod
    def power(self):
        pass


# Derived class
class WashingMachine(Appliance):

    @property
    def power(self):
        return "Washing Machine is started"


# Derived class
class Refrigerator(Appliance):

    @property
    def power(self):
        return "Refrigerator is started"


washing_machine = WashingMachine()
refrigerator = Refrigerator()

print(washing_machine.power)
print(refrigerator.power)

