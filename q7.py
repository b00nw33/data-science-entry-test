class Car:
    """
    Task 1
    - Define a class named Car with attributes: make, model, year
    - Initialize these attributes in the __init__ method
    - Add a method named describe_car() that prints information about the car as "Year Make Model"
    """
    
    def __init__(self, make, model, year):
        """
        Initialize the Car object with make, model, and year attributes
        """
        self.make = make
        self.model = model
        self.year = year
    
    def describe_car(self):
        """
        Print information about the car in the format "Year Make Model"
        """
        print(f"{self.year} {self.make} {self.model}")


# Task 2
# Create an instance of the Car class with the following attributes and call describe_car method:
# - Make: Toyota, Model: Corolla, Year: 2020

# Create a Car instance
my_car = Car("Toyota", "Corolla", 2020)

# Call the describe_car method
print("Car description:")
my_car.describe_car()

# Additional test cases to verify the class works correctly
print("\nAdditional test cases:")
car2 = Car("Honda", "Civic", 2018)
car2.describe_car()

car3 = Car("Ford", "Mustang", 2022)
car3.describe_car()

# Test accessing individual attributes
print(f"\nAccessing individual attributes:")
print(f"Make: {my_car.make}")
print(f"Model: {my_car.model}")
print(f"Year: {my_car.year}")
