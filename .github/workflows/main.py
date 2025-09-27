def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        raise ValueError("Cannot divide by zero.")
    return x / y

def main():
    print("Simple Calculator App")
    print("Operations: add, subtract, multiply, divide")
    while True:
        op = input("Enter operation (add, subtract, multiply, divide) or 'quit' to exit: ").strip()
        if op == "quit":
            print("Goodbye!")
            break
        if op not in ("add", "subtract", "multiply", "divide"):
            print("Invalid operation.")
            continue
        try:
            x = float(input("Enter first number: "))
            y = float(input("Enter second number: "))
            if op == "add":
                result = add(x, y)
            elif op == "subtract":
                result = subtract(x, y)
            elif op == "multiply":
                result = multiply(x, y)
            elif op == "divide":
                result = divide(x, y)
            print(f"Result: {result}")
        except ValueError as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
