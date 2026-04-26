def add(a, b):
    print("The sum is:", a + b)
add(5, 3)

def subtract(a, b):
    print("The difference is:", a - b)  
subtract(10, 4)

def multiply(a, b):
    print("The product is:", a * b)
multiply(6, 7) 

def divide(a, b):
    if b != 0:
        print("The quotient is:", a / b)
    else:
        print("Cannot divide by zero")  
divide(20, 5)
divide(10, 0)