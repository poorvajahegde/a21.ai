"""Number utility functions."""

def is_even(n):
    """Return True if n is an even number, False otherwise."""
    return n % 2 == 0


if __name__ == "__main__":
    # Example usage
    print(f"is_even(4) = {is_even(4)}")
    print(f"is_even(7) = {is_even(7)}")
