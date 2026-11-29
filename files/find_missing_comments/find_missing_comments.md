# Find Missing Comments

Create a function that finds Python functions without a `#` on the nearest non-blank line above them.

## Template

```python
def find_missing_comments(file_path: str) -> list[list[int | str]]:
    pass


if __name__ == "__main__":
    # Create a test Python file
    with open("sample_code.py", "w") as f:
        f.write("# This is documented\n")
        f.write("def good_function():\n")
        f.write("    pass\n")
        f.write("\n")
        f.write("def bad_function():\n")
        f.write("    pass\n")

    # Test your function
    print(find_missing_comments("sample_code.py"))  # [[5, 'bad_function']]
```

## Note

- A function definition is a line that, ignoring leading whitespace, starts with `def `
- Empty and whitespace-only lines above a `def` line are skipped
- A function counts as documented when the nearest non-blank line above it contains a `#`, including inline comments like `x = 1  # note`
- Return a list of lists: [line_number, function_name], using the line number of the `def` line
- Report just the function name (without `def`, parameters, or colon)
- If a definition has no non-blank line above it (for example, on the first line of the file), it is reported
