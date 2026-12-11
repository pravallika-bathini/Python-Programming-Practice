# Tuples, Sets and Dictionaries

# 1. Tuple
numbers = (10, 20, 30, 40, 50)

print("Tuple:", numbers)
print("First element:", numbers[0])
print("Length:", len(numbers))

# 2. Set
values = {10, 20, 20, 30, 40, 40}

print("Set:", values)

# Add an element
values.add(50)
print("After adding:", values)

# Remove duplicates
numbers = [1, 2, 2, 3, 3, 4]
unique = set(numbers)
print("Unique values:", unique)

# 3. Dictionary
student = {
    "name": "Pravallika",
    "age": 24,
    "course": "Data Science"
}

print("Student:", student)

# Access values
print("Name:", student["name"])

# Add a new key
student["city"] = "Hyderabad"

# Update a value
student["age"] = 25

# Print dictionary
print(student)

# Print keys and values
print(student.keys())
print(student.values())
