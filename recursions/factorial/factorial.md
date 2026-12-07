# Factorial

Create a recursive function that calculates the factorial of a number, where `n >= 0`.

The factorial of `n` (written as `n!`) is the product of all positive integers up to `n`, with `0! = 1`. For example, `5! = 5 × 4 × 3 × 2 × 1 = 120`.

You wrote this with a loop in [Factorial](../../repetitions/factorial/factorial.md); this time the function calls itself.

## Template

```python
def factorial(n: int) -> int:
    pass


if __name__ == "__main__":
    print(factorial(0))  # 1
    print(factorial(5))  # 120
```
