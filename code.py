import re

# It's more efficient to compile the regex once if the function is called multiple times.
EMAIL_REGEX = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")

def is_valid_email(email: str) -> bool:
    """
    Validates an email address against a regular expression pattern.

    Args:
        email: The email address string to validate.

    Returns:
        True if the email is valid, False otherwise.
    """
    # The match object is "truthy" if a match is found, and "falsy" (None) otherwise.
    # We can convert it to a boolean.
    return bool(EMAIL_REGEX.match(email))


def main():
    # Test cases for the is_valid_email function
    test_emails = [
        "rodrigomoraes!@#.com",  # Invalid: contains special characters
        "rodrigomoraes@outlook.com",  # Valid
    ]
    print(is_valid_email(test_emails[0]))  # Expected output: False