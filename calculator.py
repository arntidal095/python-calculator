a = int(input("Enter the first value: "))
b = int(input("Enter the second value: "))
sym = input("Enter your symbol (+, -, *, /): ")

if sym == '+':
    print("Result:", a + b)
elif sym == '-':
    print("Result:", a - b)
elif sym == '*':
    print("Result:", a * b)
elif sym == '/':
    if b != 0:
        print("Result:", a / b)
    else:
        print("Error: Division by zero is not allowed")
else:
    print("Invalid symbol")
