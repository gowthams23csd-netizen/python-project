#function call with parameter and without parameter
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

 
number = int(input("Enter a number: "))

if number < 0:
    print("Factorial is not defined for negative numbers.")
else:
    result = factorial(number)
    print("Factorial of", number, "is:", result)
