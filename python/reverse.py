# Reverse String Function

def reverse_string(text):
    """
    Returns the text reversed.
    
    Args:
        text (str): The string to reverse
        
    Returns:
        str: The reversed string
    """
    return text[::-1]


# Example usage
if __name__ == "__main__":
    print(reverse_string("hello"))  # Output: olleh
    print(reverse_string("world"))  # Output: dlrow
