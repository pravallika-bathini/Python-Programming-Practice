# Python Strings

# 1. Reverse a string
text = "Python"
print(text[::-1])

# 2. Check palindrome
word = "madam"

if word == word[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")

# 3. Count vowels
text = "Data Science"
count = 0

for char in text.lower():
    if char in "aeiou":
        count += 1

print("Vowel count:", count)

# 4. Count characters
text = "Python"
print("Length:", len(text))

# 5. Convert to uppercase
text = "python programming"
print(text.upper())
