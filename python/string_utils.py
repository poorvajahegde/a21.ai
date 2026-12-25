def is_palindrome(s):
    """
    Check if a string is a palindrome, ignoring punctuation, spaces, and case.
    
    Args:
        s (str): The string to check
    
    Returns:
        bool: True if the string is a palindrome, False otherwise
    """
    # Keep only letters and digits, convert to lowercase
    cleaned = ''.join(char.lower() for char in s if char.isalnum())
    
    # Compare the cleaned string with its reverse
    return cleaned == cleaned[::-1]


def word_count(s):
    """
    Count the number of words in a string.
    
    Args:
        s (str): The string to count words in
    
    Returns:
        int: The number of words in the string
    """
    if not s:
        return 0
    
    # Split by whitespace and filter out empty strings
    words = s.split()
    return len(words)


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
    Count the number of vowels in a string.
    
    Args:
        s (str): The string to count vowels in
    
    Returns:
        int: The number of vowels in the string
    """
    vowels = "aeiouAEIOU"
    return sum(1 for char in s if char in vowels)


if __name__ == "__main__":
    # Example for is_palindrome
    test_string = "A man, a plan, a canal: Panama"
    print(f'"{test_string}" is a palindrome: {is_palindrome(test_string)}')
    
    # Example for word_count
    print(f'Word count for "{test_string}": {word_count(test_string)}')
    
    # Additional examples
    print(f'"racecar" is a palindrome: {is_palindrome("racecar")}')
    print(f'Word count for "Hello world": {word_count("Hello world")}')
    print(f'Reversed "hello": {reverse_string("hello")}')
    print(f'Vowel count for "hello": {count_vowels("hello")}')
