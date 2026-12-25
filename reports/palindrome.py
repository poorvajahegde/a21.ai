def is_palindrome(s):
    """
    Check if a string is a palindrome.
    
    Args:
        s (str): The string to check.
    
    Returns:
        bool: True if the string is a palindrome, False otherwise.
    """
    # Remove non-alphanumeric characters and convert to lowercase
    cleaned = ''.join(char.lower() for char in s if char.isalnum())
    
    # Check if the cleaned string reads the same forwards and backwards
    return cleaned == cleaned[::-1]

def longest_palindromic_substring(s):
    """
    Find the longest palindromic substring in a string.
    
    Args:
        s (str): The input string.
    
    Returns:
        str: The longest palindromic substring.
    """
    if not s:
        return ""
    
    start = 0
    max_length = 1
    
    def expand_around_center(left, right):
        nonlocal start, max_length
        while left >= 0 and right < len(s) and s[left] == s[right]:
            current_length = right - left + 1
            if current_length > max_length:
                start = left
                max_length = current_length
            left -= 1
            right += 1
    
    for i in range(len(s)):
        # Check for odd-length palindromes (single character center)
        expand_around_center(i, i)
        # Check for even-length palindromes (between two characters)
        expand_around_center(i, i + 1)
    
    return s[start:start + max_length]


# Examples
if __name__ == "__main__":
    # Test is_palindrome function
    print("Testing is_palindrome function:")
    test_strings = [
        "racecar",
        "A man a plan a canal Panama",
        "race a car",
        "hello",
        "Madam",
        "Was it a car or a cat I saw?"
    ]
    
    for test_str in test_strings:
        result = is_palindrome(test_str)
        print(f"'{test_str}' -> {result}")
    
    print("\nTesting longest_palindromic_substring function:")
    test_strings2 = [
        "babad",
        "cbbd",
        "racecar",
        "abcba",
        "abacabad",
        "abcdef"
    ]
    
    for test_str in test_strings2:
        result = longest_palindromic_substring(test_str)
        print(f"'{test_str}' -> '{result}'")