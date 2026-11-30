# Python Fundamentals 
Day 1: Revision - 30.Nov. 2026

## Variables, Data Types, Input/Output and Type Conversion
## 1. Learning Objectives

- Understand variables and how to declare them.
- Identify Python's basic built-in data types.
- Use `print()` to display information.
- Use `input()` to accept information from the user.
- Understand the difference between `input()` and type conversion.
- Convert values between `str`, `int`, `float` and `bool`.
- Identify the data type of a variable

## 2. Variables

A variable is a name used to refer to a value stored in memory. Python does not require to explicitly declare a variable's data type. The type is determined dynamically based on the value assigned to it.

### Syntax

```python
variable_name = value
```

### Examples

```python
name = "Alex"
age = 25
height = 1.65
is_learning = True
```

### Important points

- Variable names are case-sensitive.
- A variable name cannot start with a number.
- Variable names can contain letters, numbers and underscores.
- Python keywords cannot be used as variable names.
- Use meaningful variable names.

### Naming convention

Python generally follows `snake_case` for variable names.

```python
first_name = "Alex"
total_marks = 95
```


## 3. Basic Data Types

Python provides several built-in data types.

| Data Type | Description | Example |
|---|---|---|
| `int` | Integer numbers | `25` |
| `float` | Decimal numbers | `1.65` |
| `str` | Text | `"Python"` |
| `bool` | Boolean values | `True`, `False` |

### Examples

```python
age = 25
temperature = 36.5
language = "Python"
is_active = True

print(type(age))
print(type(temperature))
print(type(language))
print(type(is_active))
```

### Checking a variable's data type

The `type()` function returns the type of an object.

```python
number = 100
print(type(number))
```

Output:

```text
<class 'int'>
```

## 4. Input and Output

### 4.1 Output – `print()`

The `print()` function displays information on the screen.

```python
name = "Alex"
print(name)
print("Welcome to Python!")
```

### 4.2 Input – `input()`

The `input()` function accepts information entered by the user.

```python
name = input("Enter your name: ")
print(name)
```

The `input()` function always returns a string (`str`), regardless of whether the user enters a number or text.

Example:

```python
age = input("Enter your age: ")
print(type(age))
```

If the user enters `25`, the data type is still `str`.

## 5. Type Conversion

Type conversion means converting a value from one data type to another.

### Common conversion functions

| Function | Conversion |
|---|---|
| `int()` | Converts to an integer |
| `float()` | Converts to a floating-point number |
| `str()` | Converts to a string |
| `bool()` | Converts to a Boolean |

### Examples

```python
age = int(input("Enter your age: "))
height = float(input("Enter your height: "))

print(type(age))
print(type(height))
```

### Important distinction

```python
number = input("Enter a number: ")
```

Here, `number` is a string.

```python
number = int(input("Enter a number: "))
```
Here, `number` is an integer, provided the entered value is a valid integer.

### Potential error

```python
age = int(input("Enter your age: "))
```

If the user enters `"hello"`, Python raises a `ValueError` because `"hello"` cannot be converted into an integer.
Will learn how to handle such errors in exception-handling lessons.


## 6. String Formatting – f-strings
f-strings provide a readable way to insert variable values into strings.

### Syntax

```python
print(f"Hello, {name}!")
```

### Example

```python
name = "Alex"
age = 25

print(f"My name is {name} and I am {age} years old.")
```

Output:

```text
My name is Rose and I am 25 years old.
```

**Recommendation:** Prefer f-strings when combining text and variable values.

## 7. Practice Exercise – Day 1

### Task: Personal Information Program

Write a Python program that: (python_program.py)[text](01_basic_program.py)
1. Stores a name in a variable.
2. Stores  age in another variable.
3. Stores  favourite programming language in another variable.
4. Prints all three values.
5. Prints the data type of each variable.

### Requirements

- Convert age into an integer.
- Convert height into a float.
- Store the learning status as a Boolean.
- Display all the entered information using f-strings.
- Display the data type of each variable using `type()`.

### Additional challenge

Try displaying the information in a neatly formatted output with headings and separators.


## 8. Key Takeaways

- Variables refer to values.
- Python is dynamically typed.
- `input()` returns a string.
- `print()` displays output.
- `type()` identifies an object's type.
- `int()`, `float()`, `str()` and `bool()` perform type conversion.
- f-strings make formatted output easier to read.