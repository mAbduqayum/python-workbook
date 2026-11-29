# GCD

Create a recursive function that calculates the greatest common divisor using Euclidean algorithm. `a` and `b` are non-negative integers, not both zero.

You found the GCD with a loop in [Greatest Common Divisor](../../repetitions/gcd/gcd.md); this time use the Euclidean algorithm, in a function that calls itself.

## Template

```python
def gcd(a: int, b: int) -> int:
    pass


if __name__ == "__main__":
    print(gcd(48, 18))  # 6
    print(gcd(18, 48))  # 6
```
