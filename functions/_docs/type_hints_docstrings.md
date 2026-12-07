# Type Hints and Docstrings

## Type Hints

Type hints make code more readable and help catch errors. They don't affect how Python runs your code but provide documentation and enable better tooling support.

### Basic Type Hints

```python
def add(a: int, b: int) -> int:
    return a + b

def greet(name: str) -> None:
    print(f"Hello, {name}!")

def average(a: float, b: float) -> float:
    return (a + b) / 2
```

Syntax:

- `parameter: type` - parameter type hint
- `-> type` - return type hint
- `-> None` - function doesn't return a value

### Common Type Hints

```python
def process_age(age: int) -> str:
    return f"Age: {age}"

def calculate_area(length: float, width: float) -> float:
    return length * width

def is_adult(age: int) -> bool:
    return age >= 18

def full_name(first: str, last: str) -> str:
    return first + " " + last
```

When a function returns multiple values as a tuple (covered in detail in
Chapter 5), list each value's type inside square brackets, such as
`-> tuple[int, int]` for two integers or `-> tuple[float, float]` for two floats.

### Union Type Hints

Sometimes a parameter or return value can be more than one type. Use `|`
(read as "or") to write a **union type**:

```python
def double(value: int | float) -> int | float:
    return value * 2


def first_vowel(text: str) -> str | None:
    for char in text:
        if char.lower() in "aeiou":
            return char
    return None


print(double(5))              # 10
print(double(2.5))            # 5.0
print(first_vowel("Python"))  # o
print(first_vowel("sky"))     # None
```

Common patterns:

- `int | float` - accepts or returns either an `int` or a `float`
- `str | None` - returns a `str`, or `None` when no match is found
- `A | B | C` - chain more than two types with `|` when needed

Writing `| None` on a return type (such as `str | None` or `float | None`)
is especially common for functions that return `None` when there is no valid
result.

### Why Use Type Hints?

1. **Documentation**: Makes function expectations clear
2. **IDE Support**: Better autocomplete and error detection
3. **Readability**: Easier to understand what a function expects
4. **Debugging**: Catch type errors early with tools like mypy

```python
# Clear expectations
def calculate_bmi(weight_kg: float, height_m: float) -> float:
    return weight_kg / (height_m ** 2)

# Without type hints - less clear
def calculate_bmi(weight, height):
    return weight / (height ** 2)
```

## Docstrings

Docstrings document what a function does. They appear as the first statement in a function.

### Single-Line Docstring

```python
def square(x: int) -> int:
    """Return the square of x."""
    return x * x
```

### Multi-Line Docstring

```python
def calculate_bmi(weight_kg: float, height_m: float) -> float:
    """
    Calculate Body Mass Index (BMI).

    Parameters:
        weight_kg: Weight in kilograms
        height_m: Height in meters

    Returns:
        BMI value as a float
    """
    return weight_kg / (height_m ** 2)
```

### Accessing Docstrings

```python
print(calculate_bmi.__doc__)
# Or use help()
help(calculate_bmi)
```
