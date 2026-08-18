from decimal import Decimal, getcontext, InvalidOperation

# Increase precision for calculations
getcontext().prec = 28


def to_decimal(value):
    return Decimal(str(value))


def add(a, b):
    return to_decimal(a) + to_decimal(b)


def subtract(a, b):
    return to_decimal(a) - to_decimal(b)


def multiply(a, b):
    return to_decimal(a) * to_decimal(b)


def divide(a, b):
    if to_decimal(b) == 0:
        raise ValueError("Division by zero is not allowed.")
    return to_decimal(a) / to_decimal(b)


if __name__ == "__main__":
    print("=" * 50)
    print("Precise Decimal Calculator")
    print("=" * 50)
    print("Enter float-point numbers to calculate their sum.")
    print("Type 'done' when finished.\n")

    numbers = []
    
    while True:
        try:
            user_input = input("Enter a number (or 'done' to finish): ").strip()
            
            if user_input.lower() == 'done':
                if not numbers:
                    print("No numbers entered. Please enter at least one number.")
                    continue
                break
            
            # Convert input to Decimal
            number = to_decimal(user_input)
            numbers.append(number)
            print(f"  Added: {number}")
            
        except (ValueError, TypeError, InvalidOperation):
            print(f"  ❌ Invalid input: '{user_input}'. Please enter a valid number.")
            continue
    
    result = Decimal('0')
    for value in numbers:
        result += value
    
    print("\n" + "=" * 50)
    print(f"Numbers entered: {', '.join(str(n) for n in numbers)}")
    print(f"Sum = {result}")
    print("=" * 50)

print("\nThanks for using the Precise Decimal Calculator!")