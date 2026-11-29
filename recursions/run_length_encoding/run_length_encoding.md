# Run-Length Encoding

Create a recursive function that encodes a string using run-length encoding.

Run-length encoding compresses consecutive identical characters by storing the count followed by the character. For example, "AAABBC" becomes "3A2B1C".

Assume the unencoded text contains non-digit characters only.

## Template

```python
def run_length_encode(text: str) -> str:
    pass


if __name__ == "__main__":
    print(run_length_encode("AAABBC"))  # "3A2B1C"
    print(run_length_encode(""))        # ""
```
