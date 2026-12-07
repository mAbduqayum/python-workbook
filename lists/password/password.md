# Random Password Generator

Write a function that generates a random password.

## Task

- Create a function `password(length)` that generates a random password
- `length` is at least 4
- Include at least one lowercase letter, one uppercase letter, one digit, and one special character
- Special characters: `!@#$%^&*()`
- Return the generated password string

## Examples

| Call           | Returns                      |
|----------------|------------------------------|
| `password(12)` | random 12-character password |

## Template

```python
def password(length: int) -> str:
    pass


if __name__ == "__main__":
    # Test your function
    print(password(8))   # Random 8-character password
    print(password(12))  # Random 12-character password
    print(password(16))  # Random 16-character password
```
