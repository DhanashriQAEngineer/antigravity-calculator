def add(x, y):
    """Adds two numbers."""
    return x + y

def subtract(x, y):
    """Subtracts the second number from the first."""
    return x - y

def main():
    print("Welcome to the Antigravity Calculator!")
    print("Available operations:")
    print("1. Add")
    print("2. Subtract")
    print("3. Exit")

    while True:
        choice = input("\nEnter choice (1/2/3): ")

        if choice == '3':
            print("Exiting calculator. Goodbye!")
            break

        if choice in ('1', '2'):
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid input. Please enter numbers only.")
                continue

            if choice == '1':
                print(f"{num1} + {num2} = {add(num1, num2)}")
            elif choice == '2':
                print(f"{num1} - {num2} = {subtract(num1, num2)}")
        else:
            print("Invalid Input. Please select a valid operation.")

if __name__ == "__main__":
    main()
