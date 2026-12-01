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

### Type conversion and Boolean values:

```python
a = bool(0)
b = bool(1)
c = bool("")
d = bool("False")
e = bool(-10)

print(a)
print(b)
print(c)
print(d)
print(e)
```

```text
Expected Output:

False
True
False
True
True
```
| Expression | Result | Explanation | 
| -----------| -------| ------------| 
| bool(0)	| False	| Zero is falsy| 
| bool(1)	| True	| Non-zero numbers are truthy| 
| bool("")	| False	| Empty string is falsy| 
| bool("False")	| True	| Non-empty string is truthy| 
| bool(-10)	| True	| Non-zero numbers are truthy| 

Python does not interpret the text "False" as the Boolean value False. It checks whether the string is empty or non-empty.
bool("False")  # True, bool("0")      # True, bool("Hello")  # True, bool("")       # False

-   Numeric zero -> False
-   Non-zero number -> True
-   Empty string -> False
-   Non-empty string -> True

### (f-strings and type conversion)

```python
x = "10"
y = 5

result1 = x * 2
result2 = int(x) + y

print(f"Result 1: {result1}")
print(f"Result 2: {result2}")
print(f"Data type of result1: {type(result1)}")
print(f"Data type of result2: {type(result2)}")

```
```text
Expected Output:
Result 1: 1010
Result 2: 15
Data type of result1:  < class 'str'>
Data type of result2:  < class 'int'>
```
Result 1 is 1010 because its string repetition and not integer multiplication. Hence, it repeats the string twice 1010. This is string repetition, not numerical multiplication.

### Variable assignment and dynamic typing:
```python
x = 100
print(type(x))

x = "Python"
print(type(x))

x = 25.5
print(type(x))
```
```text
Expected Output:
<class `int`>
<class `str`>
<class `float`>
```
Each assignment binds the variable name x to a new object. Python doesn't permanently associate a variable name with one data type. Python is dynamically typed, but it is also strongly typed. That means it doesn't automatically allow incompatible operations such as adding a string and an integer.

Example:
```python
name = input("Enter your name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height: "))

print("Name: " + name)
print("Age: " + age)
print("Height: " + height)
```
```text
Assume the user enters:
Rose
25
1.65
```

```text
Expected output:
Name : Rose
  print("Age: " + age)
          ~~~~~~~~^~~~~
TypeError: can only concatenate str (not "int") to str
 print("Height: " + height)
          ~~~~~~~~^~~~~
TypeError: can only concatenate str (not "float") to str

```
- "Age: " is str, whereas age is int.
- "Height: " is str, whereas height is float.
Python raises a TypeError because it cannot concatenate these incompatible types directly.

***Corrected program:***
```python

name = input("Enter your name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height: "))

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Height: {height}")
"""0r
print(f"Name: {name}\nAge: {age}\nHeight: {height}")
"""
```
```text
Expected output:
Name: Rose
Age: 25
Height: 1.65
```

### type(int) to type(float):
```python
a = 10
b = "20"
c = 5.0

result = a + int(b) + c

print(result)
print(type(result))
```
Step by step:
1. a = 10 -> int
2. int(b) = 20 -> int
3. c = 5.0 -> float

Therefore 10 + 20 + 5.0 = 35.0 Python performs numeric type promotion here- when an integer and a float participate in arithmetic addition, the integer is converted to a float for the operation. So, expected output is
```text
35.0
<class 'float'>
```

**Example:**
```python
x = 5
y = "5"

print(x + x)
print(y + y)
print(str(x) + y)
print(x * 2)
print(y * 2)
```
|Statement	| Output	| Data type| Notes | 
|----------|-------|---------|-------------| 
|x + x	| 10	| int | For integers, + performs arithmetic addition.| 
y + y	|55	|str| For strings, + performs concatenation. |
str(x) + y	|55	|str|- |
x * 2	|10	|int| For integers, * performs arithmetic multiplication.|
y * 2	|55	|str| For strings, * repeats the string.|

### Numeric string  into a float:
```python
a = input("Enter a number: ")  # User enters 10
b = 20

c = int(a) + b
d = str(c) + "5"
e = float(d)

print(c)
print(d)
print(e)

print(type(c))
print(type(d))
print(type(e))
```

| Variable	| Operation	| Value	| Data type| 
|-----------| -----------| -------| -------| 
| a	| User input| 	"10"	| str| 
| b	| Assignment	| 20	| int| 
| c	| 10 + 20	| 30	| int| 
| d	| "30" + "5"| 	"305"	| str| 
| e | float("305")| 305.0| 	float | 

```text
Expected output:
30
305
305.0
<class 'int'>
<class 'str'>
<class 'float'>
```
Python can convert strings containing valid numeric representations, 
float("305")  as  # 305.0   float("30.5")  as # 30.5    int("305")    as  # 305 but float("Python")  # ValueError.  The important distinction is that float() can convert a numeric string, but not arbitrary text.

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