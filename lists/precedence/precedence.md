# Precedence

Return the precedence level of an operator.

## Task

- Create a function `precedence(op)` that takes an operator string and returns its precedence level as an integer
- Higher numbers mean higher precedence: `1` for `'+'` and `'-'`, `2` for `'*'` and `'/'`, `3` for `'^'`, and `4` for `'~'` (unary minus)
- Return `-1` for any other string (such as `'('`)

## Template

```python
def precedence(op: str) -> int:
    pass


if __name__ == "__main__":
    # Test your function
    print(precedence('+'))  # 1
    print(precedence('-'))  # 1
    print(precedence('*'))  # 2
    print(precedence('/'))  # 2
    print(precedence('^'))  # 3
    print(precedence('~'))  # 4 (unary minus)
    print(precedence('('))  # -1
```
