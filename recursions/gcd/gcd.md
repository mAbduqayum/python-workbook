# GCD

Create a recursive function that calculates the greatest common divisor of two non-negative integers `a` and `b` (not both zero) using the Euclidean algorithm.

You found the GCD with a loop in [Greatest Common Divisor](../../repetitions/gcd/gcd.md); this time use the Euclidean rule (`gcd(a, 0) = a`, and `gcd(a, b) = gcd(b, a % b)` when `b > 0`) in a function that calls itself.

## Template

```python
def gcd(a: int, b: int) -> int:
    pass


if __name__ == "__main__":
    print(gcd(48, 18))  # 6
    print(gcd(18, 48))  # 6
```
