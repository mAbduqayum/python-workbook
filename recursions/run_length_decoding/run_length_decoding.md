# Run-Length Decoding

Create a recursive function that decodes a run-length encoded string.

Run-length encoding represents consecutive identical characters as a count followed by the character. For example, "AAABBC" is encoded as "3A2B1C".

Assume the unencoded text contains non-digit characters only, so each run is a positive integer count followed by a single non-digit character.

## Template

```python
def run_length_decode(encoded: str) -> str:
    pass


if __name__ == "__main__":
    print(run_length_decode("3A2B1C"))  # "AAABBC"
    print(run_length_decode(""))        # ""
    print(run_length_decode("12A3B"))   # "AAAAAAAAAAAABBB"
```
