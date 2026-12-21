# Infix to Postfix

Convert an infix expression to postfix notation (Reverse Polish Notation).

## Task

- Create a function `infix_to_postfix(tokens)` that takes a list of tokens in infix notation
- Return a list of tokens in postfix notation
- Use the Shunting Yard algorithm
- Treat `'~'`, the unary minus from `mark_unary`, as an operator like the others

Solve the [`precedence`](../precedence/precedence.md) exercise first. The
algorithm needs it to decide which operator binds tighter, and you can import
the function you already wrote rather than writing it a second time. (Python
can't import a file or folder whose name starts with a digit, such as
`29_precedence.py` or `05_lists`. If yours do, copy your `precedence` function
from that exercise into this file in place of the template's import.)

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
