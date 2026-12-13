# Using setdefault() method on a predefined dictionary


car = {
    'brand': 'Volkswagen',
    'style': 'Sedan',
    'model': 'Jetta'
}

# Replacing the value using setdefault method
print(car.setdefault("model", "Passat"))

# Adding a key value pair usign setdefault method
print(car.setdefault('year', 2022))

# Printing the full dictionary
print(car)
