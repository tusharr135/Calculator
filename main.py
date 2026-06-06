# Basic Calculator Program

print("=" * 40)
print("Welcome to the Basic Calculator Program!")
print("=" * 40)

def calculator():
    """Main calculator function that performs arithmetic operations"""
    while True:
        try:
            # Get first number
            num1 = float(input("\nEnter first number: "))
            
            # Get operation
            print("Operations available: +, -, *, /")
            operation = input("Enter operation (+, -, *, /): ")
            
            # Get second number
            num2 = float(input("Enter second number: "))
            
            # Validate operation
            if operation not in ['+', '-', '*', '/']:
                print("Invalid operation! Please choose +, -, *, or /")
                continue
            
            # Perform calculation
            if operation == '+':
                result = num1 + num2
                print(f"\n{num1} + {num2} = {result}")
            elif operation == '-':
                result = num1 - num2
                print(f"\n{num1} - {num2} = {result}")
            elif operation == '*':
                result = num1 * num2
                print(f"\n{num1} * {num2} = {result}")
            elif operation == '/':
                if num2 == 0:
                    print("\nError: Cannot divide by zero!")
                    continue
                result = num1 / num2
                print(f"\n{num1} / {num2} = {result}")
            
            # Ask if user wants to continue
            continue_choice = input("\nDo you want to perform another calculation? (yes/no): ").lower()
            if continue_choice not in ['yes', 'y']:
                print("\nThank you for using the calculator. Goodbye!")
                break
                
        except ValueError:
            print("Invalid input! Please enter valid numbers.")
        except Exception as e:
            print(f"An error occurred: {e}")

# Run the calculator
if __name__ == "__main__":
    calculator()
