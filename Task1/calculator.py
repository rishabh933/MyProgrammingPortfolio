# calculator.py - Simple console calculator

def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a / b

def main():
    print("Simple Calculator")
    print("Operations: +  -  *  /")
    try:
        a = float(input("Enter first number: ").strip())
        op = input("Enter operation (+ - * /): ").strip()
        b = float(input("Enter second number: ").strip())
    except ValueError:
        print("Invalid number input. Exiting.")
        return

    if op == '+':
        print("Result:", add(a, b))
    elif op == '-':
        print("Result:", sub(a, b))
    elif op == '*':
        print("Result:", mul(a, b))
    elif op == '/':
        print("Result:", div(a, b))
    else:
        print("Unknown operation")

if __name__ == "__main__":
    main()
