# Basic Calculator Program

A simple, user-friendly Python calculator that performs basic arithmetic operations.

## Description

This is a command-line calculator program that allows users to perform basic mathematical operations (addition, subtraction, multiplication, and division) with continuous calculation capability. The program includes error handling and input validation.

## Features

- **Addition (+)**: Add two numbers
- **Subtraction (-)**: Subtract two numbers
- **Multiplication (*)**: Multiply two numbers
- **Division (/)**: Divide two numbers (with zero-division protection)
- **Continuous Operation**: Perform multiple calculations in one session
- **Error Handling**: Handles invalid inputs and operations gracefully
- **User-Friendly Interface**: Clear prompts and formatted output

## Requirements

- Python 3.x

## How to Use

1. Run the program:
   ```bash
   python main.py
   ```

2. Follow the prompts:
   - Enter your first number
   - Enter the operation you want to perform (+, -, *, /)
   - Enter your second number

3. View the result

4. Choose to perform another calculation or exit

## Example Usage

```
========================================
Welcome to the Basic Calculator Program!
========================================

Enter first number: 10
Operations available: +, -, *, /
Enter operation (+, -, *, /): +
Enter second number: 5

10.0 + 5.0 = 15.0

Do you want to perform another calculation? (yes/no): yes

Enter first number: 20
Operations available: +, -, *, /
Enter operation (+, -, *, /): /
Enter second number: 4

20.0 / 4.0 = 5.0

Do you want to perform another calculation? (yes/no): no

Thank you for using the calculator. Goodbye!
```

## Error Handling

- **Invalid Operation**: If you enter an operation other than +, -, *, /, the program will ask you to try again
- **Division by Zero**: The program prevents division by zero and prompts for a new operation
- **Non-numeric Input**: If you enter a non-number, the program will catch the error and ask for valid input

## Author

Created as a Python learning project

## Notes

- The calculator supports decimal numbers (e.g., 5.5, 10.25)
- Results are displayed with full precision
- The program will continue running until you choose to exit
