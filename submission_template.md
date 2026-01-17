# AI Code Review Assignment (Python)

## Candidate
- Name: Eyu Birhanu
- Approximate time spent: 1 hour

---

# Task 1 — Average Order Value

## 1) Code Review Findings
### Critical bugs
- **Incorrect Denominator:** The function calculates the average by dividing the sum of valid amounts by `len(orders)` (the total count). This includes cancelled orders in the divisor, which mathematically deflates the average. It should divide by the count of *only* the non-cancelled orders.

### Edge cases & risks
- **ZeroDivisionError:** If `orders` is empty, or if all orders are "cancelled" (resulting in a valid count of 0), the division will cause a crash.
- **Missing Keys:** The code assumes every order dictionary contains "status" and "amount". Missing keys would raise a `KeyError`.

### Code quality / design issues
- **Coupling Logic:** The filtering and counting logic are disconnected, which led to the math error.
- **Type Safety:** Missing type hints makes the function signature unclear regarding expected input structure.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Adjusted the logic to filter the valid amounts into a separate list first.
- Calculated the average using the sum and length of the *filtered* list to ensure the math is correct.
- Added a guard clause `if not valid_orders` to safely return `0.0` and prevent division by zero.
- Added type hinting (`List`, `Dict`) for better developer experience.

### Corrected code
See `correct_task1.py`

> Note: The original AI-generated code is preserved in `task1.py`.

 ### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?
- **All Cancelled:** Pass a list where every order is "cancelled" to verify it returns `0.0` instead of crashing.
- **Empty List:** Pass `[]` to ensure it handles empty input safely.
- **Math Verification:** Test a simple case (e.g., two valid orders of 10 and 20, one cancelled) to confirm the result is 15.0, not 10.0.
- **Float Precision:** Use inputs like `10.1` and `20.2` to ensure floating-point arithmetic behaves as expected.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates average order value by summing the amounts of all non-cancelled orders and dividing by the number of orders. It correctly excludes cancelled orders from the calculation.

### Issues in original explanation
- **False Claim:** The explanation claims it "correctly excludes cancelled orders," but it only excludes them from the sum, not the count. This is a misleading statement regarding the mathematical accuracy.

### Rewritten explanation
- This function calculates the average order value by first filtering for non-cancelled orders. It sums the amounts of these valid orders and divides by the count of valid orders only. If no valid orders exist, it returns 0.0 to prevent division by zero.

## 4) Final Judgment
- Decision: Reject
- Justification: The code contains a fundamental logic error (incorrect denominator) that results in wrong business metrics. It also lacks basic safety guards against division by zero.
- Confidence & unknowns: High confidence.

---

# Task 2 — Count Valid Emails

## 1) Code Review Findings
### Critical bugs
- **Insufficient Validation:** The condition `if "@" in email` is too loose. It considers invalid strings like "@@", "user@", or "@domain" as valid emails.

### Edge cases & risks
- **False Positives:** Strings with no domain extension (e.g., "user@localhost") or multiple @ signs are counted as valid.
- **Formatting:** It does not account for whitespace or invalid characters typically forbidden in email addresses.

### Code quality / design issues
- **Weak Standard:** Using simple string inclusion for validation is below engineering standards. A Regular Expression (Regex) should be used for robust pattern matching.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Replaced the simple `@` check with a standard Regex pattern (`^[^@\s]+@[^@\s]+\.[^@\s]+$`) to enforce `User@Domain.TLD` structure.
- Imported the `re` module to handle pattern matching efficiently.
- Added type hinting for input and output.

### Corrected code
See `correct_task2.py`

> Note: The original AI-generated code is preserved in `task2.py`. 


### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?
- **Invalid Formats:** Test "user@" (missing domain), "@domain.com" (missing user), and "user@domain" (missing extension) to ensure they are rejected.
- **Double Symbols:** Test "user@@domain.com" to ensure strict handling of the `@` symbol.
- **Whitespace:** Test " user@domain.com " to ensure the Regex anchors (`^` and `$`) correctly identify/reject surrounding whitespace if not cleaned.
- **Standard Valid:** Test standard emails like "name@company.rw" to ensure valid users aren't blocked.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function counts the number of valid email addresses in the input list. It safely ignores invalid entries and handles empty input correctly.

### Issues in original explanation
- **Misleading Terminology:** The definition of "valid" in the original code (just containing "@") is incorrect and misleading. The explanation implies a level of validation that does not exist.

### Rewritten explanation
- This function counts the number of valid email addresses in a list by matching each entry against a standard regular expression pattern. It ensures that only properly formatted strings (User@Domain.TLD) are included in the count.

## 4) Final Judgment
- Decision: Request Changes
- Justification: While the function runs, the validation logic is too weak for any real-world application. It produces incorrect data by counting invalid strings. It must be updated to use Regex or strict parsing.
- Confidence & unknowns: High confidence.

---

# Task 3 — Aggregate Valid Measurements

## 1) Code Review Findings
### Critical bugs
- **Runtime Crash (Type Error):** The code attempts `float(v)` on all non-None values. If the list contains a non-numeric string (e.g., "error"), it raises a `ValueError` and crashes.
- **Incorrect Denominator:** It divides the total sum by `len(values)`, which includes `None` entries. This results in a lower, incorrect average.

### Edge cases & risks
- **Division by Zero:** If the list contains only `None` values (but length > 0), the total is 0, which is technically safe but logically wrong. If the list is empty, it crashes.
- **Mixed Input Types:** The code fails to handle mixed types (strings vs numbers) despite the explanation claiming it does.

### Code quality / design issues
- **Lack of Exception Handling:** Data aggregation functions should be robust against dirty data and should not crash on parse errors.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Implemented a `try-except` block to safely attempt float conversion, skipping values that cannot be parsed.
- Corrected the logic to calculate the average based only on the count of successfully parsed numbers (ignoring `None` and errors).
- Added a check to return `0.0` if no valid numbers are found.

### Corrected code
See `correct_task3.py`

> Note: The original AI-generated code is preserved in `task3.py`.

### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?
- **Dirty Data:** Pass `["10.5", "invalid_string", None, 20]` to ensure it ignores "invalid_string" and `None` but correctly averages the numbers.
- **All Invalid:** Pass a list of only `None` and garbage strings to ensure it returns `0.0` without crashing.
- **Type Coercion:** Test string representations of numbers (`"15.5"`) vs actual floats (`15.5`) to ensure both are handled.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates the average of valid measurements by ignoring missing values (None) and averaging the remaining values. It safely handles mixed input types and ensures an accurate average

### Issues in original explanation
- **False Safety Claim:** The explanation claims to "safely handle mixed input types," but the code crashes on non-numeric strings.
- **Logic Error:** It claims to verify an "accurate average," but the math is flawed because it includes invalid items in the count.

### Rewritten explanation
- This function calculates the average of valid numeric measurements. It iterates through the input, ignoring `None` values and safely skipping non-numeric strings that cannot be converted to a float. It returns the average of only the valid, parsed numbers.

## 4) Final Judgment
- Decision: Reject
- Justification: The code is fragile and crashes on the exact "mixed input" scenarios it claims to support. Additionally, the average calculation logic is mathematically incorrect.
- Confidence & unknowns: High confidence.