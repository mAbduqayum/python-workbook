# Tail

Create a function that prints the last n lines of a file, similar to the Unix `tail` command.

## Template

```python
def tail(file_path: str, n: int = 10) -> None:
    pass


if __name__ == "__main__":
    # Create a test file
    with open("poem.txt", "w") as f:
        f.write("Roses are red,\n")
        f.write("Violets are blue,\n")
        f.write("Python is great,\n")
        f.write("And so are you!\n")

    # Test your function
    tail("poem.txt", 2)
    # Python is great,
    # And so are you!
```

## Note

- Print each line without the trailing newline character
- If the file has fewer than n lines, print all lines
- If `n <= 0`, print nothing; open the file first so a missing file still raises `FileNotFoundError`
