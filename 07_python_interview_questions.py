# Python Interview Coding Questions

# 1. Reverse a number
num = 12345
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

print("Reverse:", reverse)


# 2. Count digits
num = 12345
count = 0

while num > 0:
    count += 1
    num = num // 10

print("Digit count:", count)


# 3. Factorial
num = 5
fact = 1

for i in range(1, num + 1):
    fact *= i

print("Factorial:", fact)


# 4. Check palindrome number
num = 121
if str(num) == str(num)[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")


# 5. Find second largest
numbers = [10, 20, 40, 30, 50]
unique = sorted(set(numbers))
print("Second largest:", unique[-2])


# 6. Count vowels
text = "Data Science"
count = 0

for char in text.lower():
    if char in "aeiou":
        count += 1

print("Vowels:", count)
