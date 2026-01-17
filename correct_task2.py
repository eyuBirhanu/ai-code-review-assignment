import re
from typing import List

def count_valid_emails(emails: List[str]) -> int:
    """
    Counts the number of valid email addresses in a list using a standard regex pattern.

    Args:
        emails: A list of candidate email strings.

    Returns:
        int: The count of emails matching the validation pattern.
    """
    # A standard regex for basic email validation (User@Domain.TLD)
    # This ensures there are characters before @, after @, and a valid domain extension.
    email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
    
    count = 0
    for email in emails:
        if re.match(email_pattern, email):
            count += 1

    return count
