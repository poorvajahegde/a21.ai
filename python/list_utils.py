#!/usr/bin/env python3
"""
List utility functions.

This module provides utility functions for working with lists.
"""

def remove_duplicates(items):
    """
    Remove duplicates from a list while preserving order.

    Args:
        items: A list of items that may contain duplicates

    Returns:
        A new list with duplicates removed, preserving the original order

    Example:
        >>> remove_duplicates([1, 2, 2, 3, 1])
        [1, 2, 3]
    """
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def find_max(items):
    """
    Find the maximum value in a list.

    Args:
        items: A list of comparable items

    Returns:
        The maximum value in the list

    Raises:
        ValueError: If the list is empty

    Example:
        >>> find_max([1, 5, 3, 9, 2])
        9
    """
    if not items:
        raise ValueError("Cannot find max of empty list")
    
    max_value = items[0]
    for item in items[1:]:
        if item > max_value:
            max_value = item
    return max_value


if __name__ == "__main__":
    # Example usage of remove_duplicates
    print("Remove duplicates example:")
    test_list = [1, 2, 2, 3, 1, 4, 4, 5]
    result = remove_duplicates(test_list)
    print(f"Input:  {test_list}")
    print(f"Output: {result}")
    
    # Example usage of find_max
    print("\nFind max example:")
    numbers = [1, 5, 3, 9, 2]
    max_val = find_max(numbers)
    print(f"Input:  {numbers}")
    print(f"Max:    {max_val}")