prices = [1000, 2500, 5000, 1500]

# First price
print(prices[0])

# Last price
print(prices[-1])

# Add new price
prices.append(3000)

# Sort prices
prices.sort()

# Total
total = sum(prices)
print("Total:", total)


#activity 2
customer = {
    "name": "Tunde Balogun",
    "age": 32,
    "city": "Abuja"
}

# Add email
customer["email"] = "tunde@email.com"

# Update age
customer["age"] = 33

# Print keys
print(customer.keys())

# Check if "phone" exists
print("phone" in customer)

# activity 3 
score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

print("Grade:", grade)


# activity 4 
prices = [1000, 2500, 500, 7500, 1200]

total = 0
for price in prices:
    total += price

print("Total:", total)

# activity 5
cities = ["Lagos", "Abuja", "London", "Kano", "Lisbon"]

for city in cities:
    if city.startswith("L"):
        print(city)


# activity 6

numbers = [10, 15, 20, 25, 30, 35]

count = 0
for num in numbers:
    if num % 2 == 0:
        count += 1

print("Even numbers:", count)

# activity 7 
def get_even_numbers(nums):
    return [num for num in nums if num % 2 == 0]

print(get_even_numbers([1, 2, 3, 4, 5, 6]))

# activity 8
def is_valid_age(age):
    return 0 <= age <= 120

print(is_valid_age(25))  # True
print(is_valid_age(150)) # False

# activity 9

def clean_name(name):
    return name.strip().title()

print(clean_name("  ahmed hassan  "))

# activity 10
def get_first_names(names):
    return [name.split()[0] for name in names]

names = ["Ahmed Hassan", "Chioma Obi", "Emeka Nwosu"]
print(get_first_names(names))

#activity 11
text = "data data engineering is fun engineering is important"

word_count = {}

for word in text.split():
    word_count[word] = word_count.get(word, 0) + 1

print(word_count)

# activity 12
import csv

with open("customers.csv", "r") as file:
    reader = csv.DictReader(file)
    
    for row in reader:
        if row["city"] == "Lagos":
            print(row)

# section 13


import csv

products = [
    {"product_id": 1, "name": "Laptop", "price": 300000},
    {"product_id": 2, "name": "Phone", "price": 150000},
    {"product_id": 3, "name": "Headphones", "price": 20000}
]

with open("products.csv", "w", newline="") as file:
    fieldnames = ["product_id", "name", "price"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    
    writer.writeheader()
    writer.writerows(products)


# exercise 14
def safe_divide(a, b):
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        return "Cannot divide by zero"
    except TypeError:
        return "Invalid input type"

print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide(10, "a"))

# exercise 15

def get_valid_age():
    while True:
        try:
            age = int(input("Enter your age: "))
            
            if 0 <= age <= 120:
                return age
            else:
                print("Age must be between 0 and 120.")
        
        except ValueError:
            print("Please enter a valid number.")

age = get_valid_age()
print("Valid age:", age)

