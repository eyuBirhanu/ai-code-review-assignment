# Write your corrected implementation for Task 3 here.
from typing import List, Union, Optional

def average_valid_measurements(values: List[Optional[Union[float, int, str]]]) -> float:
    """
    Calculates the average of valid numeric measurements from a mixed list.
    Ignores None and non-numeric strings.

    Args:
        values: A list containing numbers, strings, or None.

    Returns:
        float: The average of the valid numbers. Returns 0.0 if no valid numbers exist.
    """
    total = 0.0
    count = 0

    for v in values:
        if v is None:
            continue
        
        try:
            # Attempt to convert to float to handle strings like "10.5" or integers
            val = float(v)
            total += val
            count += 1
        except (ValueError, TypeError):
            # Skip values that cannot be converted to a number
            continue

    if count == 0:
        return 0.0

    return total / count
