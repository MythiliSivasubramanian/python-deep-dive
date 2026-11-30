"""

Task: Write a Python program that:

1. Takes two integer values from the user.
2. Performs addition, subtraction and multiplication.
3. Performs division, floor division and modulus.
4. Checks whether the first number is greater than the second.
5. Checks whether both numbers are equal.
6. Checks whether both numbers are positive using and.

"""

def user_input():
    integer_1 = int(input("\nEnter the 1st integer: "))
    integer_2 = int(input("\nEnter the 2nd integer: "))
    return integer_1, integer_2


def print_operations(int_1, int_2):

    print("\nArithmetic Operations:")

    print(f"Addition: {int_1 + int_2}")
    print(f"Subtraction: {int_1 - int_2}")
    print(f"Multiplication: {int_1 * int_2}")

    if int_2 != 0:
        print(f"Division: {int_1 / int_2}")
        print(f"Floor Division: {int_1 // int_2}")
        print(f"Modulus: {int_1 % int_2}")
    else:
        print("Division, floor division and modulus not possible with zero.")

    print("\n--- Comparison Operations ---")

    if int_1 > int_2:
        print(f"{int_1} is greater than {int_2}")
    elif int_1 == int_2:
        print(f"{int_1} is equal to {int_2}")
    else:
        print(f"{int_1} is less than {int_2}")

    print("\n--- Logical Operations ---")

    if int_1 > 0 and int_2 > 0:
        print("Both numbers are positive.")
    else:
        print("Both numbers are not positive.")


def main():
    print("\nPython Operators")
    int_1, int_2 = user_input()
    print_operations(int_1, int_2)


if __name__ == "__main__":
    main()