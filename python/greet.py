"""Greeting utilities for the application.

This module provides various functions to generate different types of greetings.
"""

def greet(name):
    """Generate a simple greeting message.

    Args:
        name (str): The name of the person to greet

    Returns:
        str: A greeting message
    """
    return f"Hello, {name}!"

def greet_with_time(name, time_of_day=None):
    """Generate a greeting message with time of day context.

    Args:
        name (str): The name of the person to greet
        time_of_day (str, optional): Time of day (morning, afternoon, evening)

    Returns:
        str: A greeting message with time context
    """
    if time_of_day:
        return f"Good {time_of_day}, {name}!"
    else:
        return f"Hello, {name}!"

def greet_formal(name):
    """Generate a formal greeting message.

    Args:
        name (str): The name of the person to greet

    Returns:
        str: A formal greeting message
    """
    return f"Greetings, {name}. It's a pleasure to meet you."

def greet_with_punctuation(name, punctuation="!"):
    """Generate a greeting message with custom punctuation.

    Args:
        name (str): The name of the person to greet
        punctuation (str): Punctuation mark to append (default: '!')

    Returns:
        str: A greeting message with custom punctuation
    """
    return f"Hello, {name}{punctuation}"

if __name__ == "__main__":
    # Example usage
    print(greet("Alice"))
    print(greet_with_time("Bob", "morning"))
    print(greet_formal("Charlie"))
    print(greet_with_punctuation("David", "?"))
