def main() -> None:
    pass


if __name__ == "__main__":
    main()

def add(x, y): return x + y
def subtract(x, y): return x - y
def multiply(x, y): return x * y


def divide(x, y):
    assert isinstance(y, object)
    return x / y


    return x / y if y != 0 else print("Error: Cannot divide by zero.")

while True:
    print("\nSelect operation:")
    print("1. Add\n2. Subtract\n3. Multiply\n4. Divide")
    choice = input("Enter choice (1/2/3/4) or 'q' to quit: ")

    if choice == 'q':
        print("your Mad")

        break
    if choice not in ('1','2','3','4'):
        print("Invalid option, try again.")
        continue

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
        continue

    if choice == '1':
        print(f"Result: {num1 + num2}")
    elif choice == '2':
        print(f"Result: {num1 - num2}")
    elif choice == '3':
        print(f"Result: {num1 * num2}")
    elif choice == '4':
        if num2 == 0:
            print("Error: Division by zero.")
        else:
            print(f"Result: {num1 / num2}")

    next_calc = input("Another calculation? (yes/no): ").strip().lower()
    if next_calc != 'yes':
        print("Thanks for using the calculator!")

        break

