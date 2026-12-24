### Assignment 9: Abstract Methods in Base Class

# Create an abstract base class named `Employee` with an abstract method `calculate_salary`.
# Create two derived classes `FullTimeEmployee` and `PartTimeEmployee` that implement the `calculate_salary` method.
# Create objects of the derived classes and call the `calculate_salary` method.


from abc import ABC, abstractmethod

# Abstract base class
class Employee(ABC):

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def calculate_salary(self):
        pass


# Derived class
class FullTimeEmployee(Employee):

    def __init__(self, name, monthly_salary):
        super().__init__(name)
        self.monthly_salary = monthly_salary

    def calculate_salary(self):
        return self.monthly_salary


# Derived class
class PartTimeEmployee(Employee):

    def __init__(self, name, hourly_rate, hours_worked):
        super().__init__(name)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked



emp1 = FullTimeEmployee("Ankith", 50000)
emp2 = PartTimeEmployee("Bheema", 500, 80)


print(f"{emp1.name} Salary: Rs {emp1.calculate_salary()}")
print(f"{emp2.name} Salary: Rs {emp2.calculate_salary()}")
