import os

def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result = result * i
    return result

if __name__ == "__main__":
    n = int(os.environ.get("N", 5))
    print("Factorial:", factorial(n))
