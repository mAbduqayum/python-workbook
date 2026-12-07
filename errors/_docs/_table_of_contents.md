# Table of Contents

```mermaid
mindmap
    root((Error Handling))
        Catching
            try/except
            several exceptions
            as e
            else clause
            finally
        Raising
            raise
            re-raise
            where to catch
            assert
        Built-in Exceptions
            ValueError
            TypeError
            KeyError
            IndexError
            ZeroDivisionError
            FileNotFoundError
        Best Practices
            Be specific
            Keep try short
            Don't silence errors
```

## Outcomes

- Read Python exceptions and catch specific error types with `try`, `except`, `else`, and `finally`
- Validate inputs by raising built-in exceptions with clear messages and using `assert` for internal checks
- Decide where to handle an error and when to check conditions first versus catching exceptions
- Keep `try` blocks small and avoid silencing unexpected bugs

## Recommended Reading Order

1. [`error_basics.md`](error_basics.md) - try/except, common exceptions, what not to do
2. [`raising_errors.md`](raising_errors.md) - raise, where to catch, check first or catch
3. [`error_examples.md`](error_examples.md) - Question → Solution format
