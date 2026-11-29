"""
Create a Python program that:
1. Stores a name in a variable.
2. Stores  age in another variable.
3. Stores  favourite programming language in another variable.
4. Prints all three values.
5. Prints the data type of each variable.
"""

name = input("Enter your name: ")
age = int(input("Enter your age: "))
programming_language = input("Enter your favourite programming language: ")

print("\n--- Personal Information ---")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Favourite programming language: {programming_language}")

print("\n--- Data Types ---")
print(f"Name: {type(name)}")
print(f"Age: {type(age)}")
print(f"Programming language: {type(programming_language)}")