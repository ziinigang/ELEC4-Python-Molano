
# Name: Zheena Collene V. Molano
# Section: IV-BSIT-B
# Activity: P6 - Recursion Toolkit
# Date: December 5, 2026


# Calculates the factorial of a number using recursion.
# Base case: If n is 0 or 1, return 1.
# Recursive call: Multiply n by factorial of n - 1.
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# Returns the nth Fibonacci number using recursion.
# Base case: If n is 0, return 0. If n is 1, return 1.
# Recursive call: Add the previous two Fibonacci numbers.
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# Calculates the sum of numbers from 1 to n using recursion.
# Base case: If n is 0, return 0.
# Recursive call: Add n to the sum of numbers from 1 to n - 1.
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Checks if a target value exists in a list using recursion.
# Base case: If the list is empty, return False.
# Recursive call: Search the remaining list after checking the first item.
def search(items, target):
    if len(items) == 0:
        return False

    if items[0] == target:
        return True

    return search(items[1:], target)


# Displays the first n Fibonacci terms recursively.
# Base case: Stop when the requested number of terms reaches 0.
# Recursive call: Display the next term using the updated values.
def display_fibonacci_terms(n, first=0, second=1):
    if n == 0:
        return

    print(first, end=" ")
    display_fibonacci_terms(n - 1, second, first + second)


# Gets a valid non-negative integer from the user.
def get_number(prompt):
    while True:
        try:
            number = int(input(prompt))

            if number >= 0:
                return number

            print("Please enter a non-negative number.")

        except ValueError:
            print("Invalid input. Please enter a whole number.")


# Main menu of the program.
def main():
    while True:
        print("\n================================")
        print("       RECURSION TOOLKIT")
        print("================================")
        print("[1] Factorial")
        print("[2] Fibonacci")
        print("[3] Sum of Numbers")
        print("[4] Recursive Search")
        print("[5] Exit")
        print("================================")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            number = get_number("Enter a number: ")
            print("Factorial:", factorial(number))

        elif choice == "2":
            number = get_number("Enter the number of terms: ")

            print("Nth Fibonacci number:", fibonacci(number))

            print("First", number, "Fibonacci terms:")
            display_fibonacci_terms(number)
            print()

        elif choice == "3":
            number = get_number("Enter a number: ")
            print("Sum from 1 to", number, ":", sum_numbers(number))

        elif choice == "4":
            user_items = input("Enter list items separated by commas: ")
            items = [item.strip() for item in user_items.split(",")]

            target = input("Enter the value to search for: ").strip()

            if search(items, target):
                print(target, "was found in the list.")
            else:
                print(target, "was not found in the list.")

        elif choice == "5":
            print("Thank you for using the Recursion Toolkit!")
            break

        else:
            print("Invalid choice. Please select from 1 to 5.")


if __name__ == "__main__":
    main()
