def reverse_string(s):
    """Return the string reversed."""
    return s[::-1]


def is_palindrome(s):
    """Check if string is palindrome, ignoring spaces and case."""
    # Remove spaces and convert to lowercase for comparison
    cleaned = s.replace(' ', '').lower()
    return cleaned == cleaned[::-1]


def count_vowels(s):
    """Count the number of vowels in the string."""
    vowels = 'aeiouAEIOU'
    return sum(1 for char in s if char in vowels)


if __name__ == '__main__':
    # Example usage
    print("Reverse 'hello':", reverse_string('hello'))
    print("Is 'A man a plan a canal Panama' palindrome?:", is_palindrome('A man a plan a canal Panama'))
    print("Vowel count in 'Hello World':", count_vowels('Hello World'))
