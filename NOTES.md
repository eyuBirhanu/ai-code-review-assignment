# Assumptions & Design Decisions

## 1. General Engineering Standards
- **Type Hinting:** I added standard Python type hints (`from typing import ...`) to all functions. While the original AI code did not use them, explicit typing is a critical practice for code clarity and tooling support in a production environment.
- **Docstrings:** I included Google-style docstrings to ensure the purpose, arguments, and return values are clearly documented, which is essential for AI model training data.

## 2. Task 2: Validation Strategy
- **Why Regex?** The original check (`"@" in email`) was insufficient for determining validity. I chose to use the standard `re` library with a basic pattern (`User@Domain.TLD`) instead of manual string parsing.
- **Trade-off:** This approach balances robustness with simplicity. It rejects obvious edge cases (like whitespace or missing domains) without implementing the full complexity of RFC 5322, which would be overkill for this scope.

## 3. Task 3: Handling "Mixed Inputs"
- **Assumption:** The requirement stated the function handles "mixed input types." I assumed this meant the function should attempt to recover valid data (e.g., parsing the string `"10.5"` into a float) rather than just crashing.
- **Implementation:** I used a `try-except` block to convert values where possible and silently ignore "garbage" strings (like `"error"`), ensuring the pipeline remains resilient.