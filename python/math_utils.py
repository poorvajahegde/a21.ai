# Math utility functions

def square(n):
    """
    Calculate the square of a number.
    
    Args:
        n (int): The number to square
    
    Returns:
        int: The square of n
    """
    return n * n

def cube(n):
    """
    Calculate the cube of a number.
    
    Args:
        n (int): The number to cube
    
    Returns:
        int: The cube of n
    """
    return n * n * n

def factorial(n):
    """
    Calculate the factorial of a number iteratively.
    
    Args:
        n (int): The number to calculate factorial for
    
    Returns:
        int: The factorial of n
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

if __name__ == "__main__":
    # Example usage
    print(f"Square of 5: {square(5)}")
    print(f"Cube of 4: {cube(4)}")
    print(f"Factorial of 6: {factorial(6)}")
