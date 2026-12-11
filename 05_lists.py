# Python Lists

# 1. Create a list
numbers = [10, 20, 30, 40, 50]
print(numbers)

# 2. Find maximum and minimum
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))

# 3. Find the sum
print("Sum:", sum(numbers))

# 4. Add an element
numbers.append(60)
print(numbers)

# 5. Remove duplicates
values = [1, 2, 2, 3, 4, 4, 5]
unique_values = list(set(values))
print(unique_values)

# 6. Find second largest number
numbers = [10, 25, 40, 30, 50]
unique_numbers = sorted(set(numbers))
print("Second largest:", unique_numbers[-2])

# 7. Sort a list
numbers.sort()
print("Sorted:", numbers)
