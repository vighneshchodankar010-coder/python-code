# Main program that imports and uses the mymath module
import mymath


def main():
    while True:
        print("\n----- Math Module Menu -----")
        print("1 - Factorial")
        print("2 - Check prime")
        print("3 - Reverse a number")
        print("4 - Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "4":
            print("Goodbye!")
            break

        if choice not in ("1", "2", "3"):
            print("Invalid choice. Please select 1 to 4.")
            continue

        try:
            n = int(input("Enter an integer: "))
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if choice == "1":
            result = mymath.factorial(n)
            if result is None:
                print("Factorial is not defined for negative numbers.")
            else:
                print(f"Factorial of {n} is {result}")
        elif choice == "2":
            if mymath.is_prime(n):
                print(f"{n} is a prime number")
            else:
                print(f"{n} is not a prime number")
        else:
            print(f"Reverse of {n} is {mymath.reverse_number(n)}")


main()
