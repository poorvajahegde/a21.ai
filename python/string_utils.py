def is_palindrome(s):
    """
    Check if a string is a palindrome, ignoring spaces, punctuation, and case.
    
    Args:
        s (str): The string to check
    
    Returns:
        bool: True if the string is a palindrome, False otherwise
    """
    # Convert to lowercase and keep only alphanumeric characters
    cleaned = ''.join(char.lower() for char in s if char.isalnum())
    return cleaned == cleaned[::-1]


def reverse_string(s):
    """
    Reverse a string.
    
    Args:
        s (str): The string to reverse
    
    Returns:
        str: The reversed string
    """
    return s[::-1]


def count_vowels(s):
    """
    Count the vowels in a string (case insensitive).
    
    Args:
        s (str): The string to count vowels in
    
    Returns:
        int: The number of vowels in the string
    """
    vowels = 'aeiouAEIOU'
    return sum(1 for char in s if char in vowels)


if __name__ == "__main__":
    # Example usage
    test_string = "A man, a plan, a canal: Panama"
    print(f"'{test_string}' is a palindrome: {is_palindrome(test_string)}")
    
    test_string2 = "hello world"
    print(f"'{test_string2}' reversed: '{reverse_string(test_string2)}'")
    
    test_string3 = "The quick brown fox jumps over the lazy dog"
    print(f"'{test_string3}' has {count_vowels(test_string3)} vowels")