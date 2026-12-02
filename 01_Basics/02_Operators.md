### Operators in Python

Operators are special symbols or keywords used to perform operations on variables and values.

1.  Arithmetic operators
2.  Assignment operators
3.  Comparison operators
4.  Logical operators
5.  Identity operators
6.  Membership operators
7.  Bitwise operators

#### Arithmetic Operators:
Python supports the following arithmetic operators:
|Operator	|Name	|Example	|Result|
|-----------|-------|-----------|------|
|+	|Addition	|10 + 3	|13|
|-	|Subtraction |	10 - 3	|7
|*	|Multiplication	|10 * 3	|30
|/	|Division	|10 / 3	|3.333...
|//	|Floor division	|10 // 3	|3
|%	|Modulus	|10 % 3	|1
|**	|Exponentiation	|10 ** 3	|1000

**Division /:**
Returns a floating-point result, even when the division is exact. 
```python 
print(10 / 2)

Output: 5.0
```
***Floor division //:***
Returns the quotient rounded down to the nearest integer (or lower whole-number value).
```python 
print(10 // 3)
print(-10 // 3)

Output:
3
-4
```
Notice that floor division rounds towards negative infinity, not simply towards zero.

***Modulus %:***
Returns the remainder after division.
```python print(10 % 3) ``` returns the Output: 1. 

***Exponentiation ** :***
Raises a number to a power. ```python print(2 ** 3) ```returns the output 8. 

Example: Let's calculate the total cost of purchasing products.
```python 

product_price = 25.50
quantity = 4

total_cost = product_price * quantity

print(f"Total cost: €{total_cost:.2f}")

```
Output will be Total cost: €102.00. 