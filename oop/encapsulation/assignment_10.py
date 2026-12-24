### Assignment 10: Encapsulation in Data Classes

# Create a data class named `Product` with private attributes `product_id`, `name`, and `price`.
# Add methods to get and set these attributes.
# Ensure that the price cannot be set to a negative value.

class Product:
    def __init__(self,product_id,name,price):
        self.__product_id = product_id
        self.__name = name

        if price >= 0:
            self.__price = price
        else:
            raise ValueError("Price cannot be negative")

    def get_product_id(self):
        return self.__product_id

    def get_name(self):
        return self.__name

    def get_price(self):
        return self.__price

    def set_product_id(self,product_id):
        self.__product_id = product_id

    def set_name(self,name):
        self.__name = name

    def set_price(self,price):
        if price < 0:
            return "Price cannot be negative"

        self.__price = price
        return "Price updated successfully"


product1 = Product(101, "Laptop", 50000)

print(product1.get_product_id())
print(product1.get_name())
print(product1.get_price())

print(product1.set_price(45000))
print(product1.get_price())

print(product1.set_price(-1000))
print(product1.get_price())
