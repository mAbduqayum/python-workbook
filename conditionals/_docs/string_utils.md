# String Utilities

## String Operations for Conditional Logic

| Operation     | Example                              | Result                                  | Purpose                                        |
|---------------|--------------------------------------|-----------------------------------------|------------------------------------------------|
| `==` operator | `"cat" == "dog"`<br>`"cat" == "cat"` | `False`<br>`True`                       | Compare strings for exact equality             |
| `in` operator | `"a" in "hello"`<br>`"e" in "hello"` | `False`<br>`True`                       | Check if character/substring exists in string  |
| Unpacking     | `a, b = "hi"`<br>`x, y, z = "cat"`   | `a="h", b="i"`<br>`x="c", y="a", z="t"` | Extract characters by unpacking into variables |
| `len()`       | `len("hello")`                       | `5`                                     | Get the number of characters in a string       |
| `ord()`       | `ord("A")`                           | `65`                                    | Convert character to ASCII/Unicode code        |
| `chr()`       | `chr(65)`                            | `"A"`                                   | Convert ASCII/Unicode code to character        |

## String Methods

| Method       | Example                                                | Result                      | Purpose                                                 |
|--------------|--------------------------------------------------------|-----------------------------|---------------------------------------------------------|
| `.lower()`   | `"Hello".lower()`                                      | `"hello"`                   | Convert to lowercase for case-insensitive comparisons   |
| `.upper()`   | `"hello".upper()`                                      | `"HELLO"`                   | Convert to uppercase                                    |
| `.title()`   | `"hello WORLD".title()`                                | `"Hello World"`             | Capitalize each word's first letter, lowercase the rest |
| `.isdigit()` | `"5".isdigit()`<br>`"a".isdigit()`                     | `True`<br>`False`           | Check if non-empty string is all digits                 |
| `.isalpha()` | `"a".isalpha()`<br>`"5".isalpha()`                     | `True`<br>`False`           | Check if non-empty string is all letters                |
| `.isalnum()` | `"a5".isalnum()`<br>`"a!".isalnum()`                   | `True`<br>`False`           | Check if non-empty string is all letters or digits      |
| `.isspace()` | `" ".isspace()`<br>`"\t".isspace()`<br>`"a".isspace()` | `True`<br>`True`<br>`False` | Check if non-empty string is all whitespace             |
