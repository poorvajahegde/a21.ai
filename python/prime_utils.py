#!/usr/bin/env python3
"""
Prime number utilities.

This module provides functions to check if a number is prime and to generate
prime numbers up to a given limit.
"""

def is_prime(n):
    """Check if a number is prime.

    Args:
        n (int): The number to check

    Returns:
        bool: True if the number is prime, False otherwise
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    # Check odd divisors up to sqrt(n)
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

def primes_up_to(n):
    """Generate a list of prime numbers up to n (inclusive).

    Args:
        n (int): The upper limit (inclusive)

    Returns:
        list: A list of prime numbers up to n
    """
    primes = []
    for i in range(2, n + 1):
        if is_prime(i):
            primes.append(i)
    return primes


if __name__ == "__main__":
    # Test the functions
    print(f"is_prime(7): {is_prime(7)}")
    print(f"primes_up_to(20): {primes_up_to(20)}")
