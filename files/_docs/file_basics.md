# File Basics

## Opening Files

Use the `open()` function to open a file:

```python
file = open("example.txt", "r")
content = file.read()
file.close()
```

### File Modes

| Mode  | Description                                 |
|-------|---------------------------------------------|
| `'r'` | Read (default) - file must exist            |
| `'w'` | Write - creates new or truncates existing   |
| `'a'` | Append - creates new or appends to existing |
| `'x'` | Exclusive create - fails if file exists     |

## Context Managers

Always use the `with` statement to open a file. It closes the file when its block
ends, even if an exception stops the block early:

```python
with open("example.txt", "r") as file:
    content = file.read()
# file is automatically closed here
```

To work with several files at once, list them in parentheses:

```python
with (
    open("input.txt") as infile,
    open("output.txt", "w") as outfile,
):
    outfile.write(infile.read())
```

## Reading Files

### Read entire file

```python
with open("file.txt", "r") as f:
    content = f.read()  # Returns entire file as string
```

### Read line by line

Each line ends with a newline. `strip()` removes it, along with any spaces or tabs at either end.

```python
with open("file.txt", "r") as f:
    for line in f:
        print(line.strip())
```

Give `strip()` the characters to remove, and it removes those instead:
`"Hi!?".strip("!?")` gives `"Hi"`. `rstrip()` strips only the right end and
`lstrip()` only the left, so `line.rstrip("\n")` removes the newline and keeps
the spaces in front. `startswith()` checks how a string begins:
`line.startswith("#")` is `True` for a line that starts with `#`.

### Read all lines as list

```python
with open("file.txt", "r") as f:
    lines = f.readlines()  # Returns list of lines (with newlines)
```

### Read single line

```python
with open("file.txt", "r") as f:
    first_line = f.readline()  # Returns first line
    second_line = f.readline()  # Returns second line
```

## Writing Files

### Write string to file

```python
with open("file.txt", "w") as f:
    f.write("Hello, World!\n")
```

### Write multiple lines

```python
lines = ["line 1", "line 2", "line 3"]
with open("file.txt", "w") as f:
    for line in lines:
        f.write(line + "\n")
```

Or using `writelines()` (note: doesn't add newlines automatically):

```python
lines = ["line 1\n", "line 2\n", "line 3\n"]
with open("file.txt", "w") as f:
    f.writelines(lines)
```

## Appending to Files

```python
with open("file.txt", "a") as f:
    f.write("New line at the end\n")
```

## Encoding

`open()` reads and writes text files as UTF-8 by default. Pass `encoding=` when a file uses a different encoding:

```python
with open("legacy.txt", "r", encoding="latin-1") as f:
    content = f.read()
```

## Common Patterns

### Count lines in a file

```python
with open("file.txt", "r") as f:
    line_count = sum(1 for _ in f)
```

### Process each line

```python
with open("file.txt", "r") as f:
    for line_num, line in enumerate(f, 1):
        print(f"{line_num}: {line.strip()}")
```

### Copy file content

```python
with open("source.txt", "r") as src, open("dest.txt", "w") as dst:
    dst.write(src.read())
```
