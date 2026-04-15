#Write a program to select a ride according to your preference. The ride is divided into two major categories: 1. Bike 2. Car And further, bikes and cars are divided into 2 subcategories. To give the user better selection options.
print("Welcome to Ride is Fun!")
print("Please select a category:")
print("1. Bike")
print("2. Car")
category = int(input("Enter your choice (1 or 2): "))
if category == 1:
    print("You selected Bike. Please select a type:")
    print("1. Mountain Bike")
    print("2. Road Bike")
    bike_type = int(input("Enter your choice (1 or 2): "))
    if bike_type == 1:
        print("You selected Mountain Bike.")
    elif bike_type == 2:
        print("You selected Road Bike.")
    else:
        print("Invalid choice for bike type.")
elif category == 2:
    print("You selected Car. Please select a type:")
    print("1. Sedan")
    print("2. SUV")
    car_type = int(input("Enter your choice (1 or 2): "))
    if car_type == 1:
        print("You selected Sedan.")
    elif car_type == 2:
        print("You selected SUV.")
    else:
        print("Invalid choice for car type.")
else:
    print("Invalid choice for category.")