import re

EMAIL_REGEX = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")

def is_valid_email(email: str) -> bool:
    """
    Validates an email address against a regular expression pattern.

    Args:
        email: The email address string to validate.

    Returns:
        True if the email is valid, False otherwise.
    """
  
    return bool(EMAIL_REGEX.match(email))

teste = "rodrigomoraes@outlook.com"
def main():
    
    test_emails = [
        "rodrigomoraes!@#.com",  
        "rodrigomoraes@outlook.com",  
    ]
    print(is_valid_email(test_emails[0]))