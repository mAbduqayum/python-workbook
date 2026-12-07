# Convert to Any Base

Write a function that converts a decimal number to any base (2-36).

## Task

- Create a function `to_base(n, base)` that takes a non-negative integer `n` and a target base
- Return the representation in the target base as a string, using uppercase `A`–`Z` for digits 10–35

## Examples

| Call               | Returns  |
|--------------------|----------|
| `to_base(10, 2)`   | `"1010"` |
| `to_base(255, 16)` | `"FF"`   |
| `to_base(0, 10)`   | `"0"`    |
