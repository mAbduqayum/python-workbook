# Infix to Postfix

Convert an infix expression to postfix notation (Reverse Polish Notation).

## Task

- Create a function `infix_to_postfix(tokens)` that takes a list of tokens in infix notation
- Return a list of tokens in postfix notation
- Use the Shunting Yard algorithm
- Treat `'~'`, the unary minus from `mark_unary`, as an operator like the others

Solve the [`precedence`](../precedence/precedence.md) exercise first. The
algorithm needs it to decide which operator binds tighter, and you can import
the function you already wrote rather than writing it a second time. (If you
keep your `.py` files in one flat folder instead of this workbook's subfolders,
write `from precedence import precedence`, and name the file `precedence.py`
rather than `29_precedence.py` because imported module filenames must start with
a letter, not a digit.)

## Template

```python
from lists.precedence.precedence import precedence


def infix_to_postfix(tokens: list[str]) -> list[str]:
    pass


if __name__ == "__main__":
    # Test your function
    print(infix_to_postfix(['3', '+', '5', '*', '2']))
    # ['3', '5', '2', '*', '+']

    print(infix_to_postfix(['(', '3', '+', '5', ')', '*', '2']))
    # ['3', '5', '+', '2', '*']
```
