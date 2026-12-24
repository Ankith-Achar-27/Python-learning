### Assignment 7: Combining Encapsulation and Inheritance


# Create a base class named `Person` with private attributes `name` and `age`.
# Add methods to get and set these attributes.
# Create a derived class named `Student` that adds an attribute `student_id`.
# Create an object of the `Student` class and test the encapsulation.


class Person:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    # getters
    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    # setters
    def set_name(self, name):
        self.__name = name

    def set_age(self, age):
        if age > 0:
            self.__age = age
        else:
            print("Invalid age")


class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id


student1 = Student("James", 22, "123")


print(student1.get_name())
print(student1.get_age())


student1.set_name("John")
student1.set_age(23)

print(student1.get_name())
print(student1.get_age())

print(student1.student_id)
