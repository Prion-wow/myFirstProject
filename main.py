#!/usr/bin/env python3
"""
A simple Hello World script with a basic calculation task.
"""

def main():
    """Main function to run the script."""
    # Hello World
    print("Hello, World!")
    
    # Simple task: calculate and display the sum of numbers
    numbers = [1, 2, 3, 4, 5, 6]
    total = sum(numbers)
    print(f"\nSum of {numbers} = {total}")
    
    # Another simple task: ask for user input
    name = input("\nWhat's your name? ")
    print(f"Nice to meet you, {name}!")

if __name__ == "__main__":
    main()
