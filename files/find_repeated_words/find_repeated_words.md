# Find Repeated Words

Create a function that finds consecutively repeated words in a file.

## Template

```python
def find_repeated_words(file_path: str) -> list[list[int | str]]:
    pass


if __name__ == "__main__":
    # Create a test file
    with open("sample.txt", "w") as f:
        f.write("The the quick brown fox\n")
        f.write("jumped over over the\n")
        f.write("the lazy dog.\n")

    # Test your function
    print(find_repeated_words("sample.txt"))
    # [[1, 'the'], [2, 'over'], [3, 'the']]
```

## Note

- Words are separated by whitespace
- A repeated word appears twice in a row (e.g., "the the")
- Comparison should be case-insensitive ("The the" counts as repeated)
- Strip leading and trailing punctuation (`.,!?;:'"`) from each word before comparing and recording it (e.g., "Hello, hello!" records "hello")
- Tokens that are only punctuation (empty after stripping) do not count as repeated words
- Check across line boundaries (word at end of line followed by same word at start of next line)
- Return list of lists: [line_number, word] where line_number is where the second occurrence appears
- The word in the list should be lowercase
