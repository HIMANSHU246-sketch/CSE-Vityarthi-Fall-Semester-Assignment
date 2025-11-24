import math

def factorial(n):
    """Calculate factorial of n (n!)."""
    if n < 0:
        return "Factorial not defined for negative numbers."
    result = 1
    for i in range(2, n+1):
        result *= i
    return result

def is_palindrome_number(n):
    """Check if a number is a palindrome."""
    s = str(n)
    return s == s[::-1]

def sum_of_digits(n):
    """Calculate sum of digits of a number."""
    return sum(int(d) for d in str(abs(n)))

def digital_root(n):
    """Calculate digital root of a number (repeated sum of digits until single digit)."""
    while n > 9:
        n = sum_of_digits(n)
    return n

def is_prime(n):
    """Check if number is prime using simple method."""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def prime_factors(n):
    """Return the list of prime factors of a number."""
    factors = []
    # Check for 2s
    while n % 2 == 0:
        factors.append(2)
        n //= 2
    # Check odd factors
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        while n % i == 0:
            factors.append(i)
            n //= i
    if n > 2:
        factors.append(n)
    return factors

def fibonacci_sequence(n):
    """Generate first n Fibonacci numbers."""
    sequence = []
    a, b = 0, 1
    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b
    return sequence

def interactive_menu():
    print("Welcome to Educational Math Toolkit")
    while True:
        print("\nChoose an option:")
        print("1. Factorial Calculator")
        print("2. Palindrome Number Checker")
        print("3. Sum of Digits Calculator")
        print("4. Digital Root Calculator")
        print("5. Prime Number Check")
        print("6. Prime Factorization")
        print("7. Generate Fibonacci Sequence")
        print("0. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            num = int(input("Enter a non-negative integer: "))
            print(f"Factorial of {num} is {factorial(num)}")

        elif choice == "2":
            num = int(input("Enter an integer: "))
            print(f"{num} is a palindrome: {is_palindrome_number(num)}")

        elif choice == "3":
            num = int(input("Enter an integer: "))
            print(f"Sum of digits of {num} is {sum_of_digits(num)}")

        elif choice == "4":
            num = int(input("Enter an integer: "))
            print(f"Digital root of {num} is {digital_root(num)}")

        elif choice == "5":
            num = int(input("Enter a number: "))
            print(f"{num} is prime: {is_prime(num)}")

        elif choice == "6":
            num = int(input("Enter a number: "))
            factors = prime_factors(num)
            print(f"Prime factors of {num} are: {factors}")

        elif choice == "7":
            n = int(input("Enter how many Fibonacci numbers to generate: "))
            fib_seq = fibonacci_sequence(n)
            print(f"First {n} Fibonacci numbers: {fib_seq}")

        elif choice == "0":
            print("Thank you for using Educational Math Toolkit.")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    interactive_menu()
