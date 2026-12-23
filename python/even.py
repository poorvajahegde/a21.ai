# Check if a number is even

def is_even(n):
    """
    Returns True if n is even, False otherwise.
    
    Args:
        n (int): The number to check
        
    Returns:
        bool: True if n is even, False if n is odd
    """
    return n % 2 == 0

# Example usage
if __name__ == "__main__":
    print(is_even(4))  # Should print True
    print(is_even(7))  # Should print False
