#!/usr/bin/env python3
"""
Square a number.

This module provides a function to calculate the square of a number.
"""

def square(n):
    """Calculate the square of a number.

    Args:
        n (int or float): The number to square

    Returns:
        int or float: The square of n (n * n)
    """
    return n * n


if __name__ == "__main__":
    # Example usage
    print(square(5))   # Should print 25
    print(square(-3))  # Should print 9
    print(square(2.5)) # Should print 6.25
