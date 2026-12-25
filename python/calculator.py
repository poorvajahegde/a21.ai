#!/usr/bin/env python3
"""Calculator module with basic arithmetic operations."""

def add(a, b):
    """Return the sum of two numbers."""
    return a + b

def subtract(a, b):
    """Return the difference of two numbers."""
    return a - b

def multiply(a, b):
    """Return the product of two numbers."""
    return a * b

def divide(a, b):
    """Return the quotient of two numbers.

    Raises:
        ValueError: If dividing by zero.
    """
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b
