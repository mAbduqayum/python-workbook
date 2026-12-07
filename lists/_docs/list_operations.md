# List Operations and Methods

## List Operations

### Length

```python
fruits = ["apple", "banana", "cherry"]
print(len(fruits))  # 3

empty = []
print(len(empty))  # 0
```

### Concatenation

```python
list1 = [1, 2, 3]
list2 = [4, 5, 6]
combined = list1 + list2  # [1, 2, 3, 4, 5, 6]

# Original lists unchanged
print(list1)  # [1, 2, 3]
```

### Repetition

```python
zeros = [0] * 5  # [0, 0, 0, 0, 0]
pattern = [1, 2] * 3  # [1, 2, 1, 2, 1, 2]
```

> **Note:** Repetition is safe for numbers and strings, but not for nested lists: `[[0] * 3] * 3` makes three
> references to the *same* row. See [`nested_list.md`](nested_list.md) for the right way to build a 2D list.

### Membership Testing

```python
fruits = ["apple", "banana", "cherry"]

print("apple" in fruits)  # True
print("grape" in fruits)  # False
print("grape" not in fruits)  # True
```

### Comparison

```python
# Lexicographic comparison
print([1, 2, 3] == [1, 2, 3])  # True
print([1, 2] < [1, 2, 3])  # True (shorter, same prefix)
print([1, 3] > [1, 2, 5])  # True (3 > 2 at index 1)
```

## Common List Methods

Lists are **mutable** (can be changed after creation).

> **Note: What does "mutable" mean?**
>
> Mutable means the list can be modified after creation; you can add, remove, or change elements without creating a new
> list. This is different from immutable types like strings or tuples, which cannot be changed once created.
>
> **Important**: When you modify a list, all variables pointing to that list see the change. This is why understanding
> list copying (covered later) is crucial to avoid unexpected bugs.

These methods change the list itself. They return `None`, except `pop()`, which takes an optional index (defaulting to
the last item, `-1`) and returns the item it removed:

| Method         | Description                            | Example                 | List after     |
|----------------|----------------------------------------|-------------------------|----------------|
| `append(x)`    | Add x to end                           | `[1, 2].append(3)`      | `[1, 2, 3]`    |
| `insert(i, x)` | Insert x at index i                    | `[1, 3].insert(1, 2)`   | `[1, 2, 3]`    |
| `extend(iter)` | Add all items from iterable            | `[1, 2].extend([3, 4])` | `[1, 2, 3, 4]` |
| `remove(x)`    | Remove first x                         | `[1, 2, 1].remove(1)`   | `[2, 1]`       |
| `pop()`        | Remove and return last item (index -1) | `[1, 2, 3].pop()`       | `[1, 2]`       |
| `pop(i)`       | Remove and return item at index i      | `[1, 2, 3].pop(1)`      | `[1, 3]`       |
| `sort()`       | Sort in place                          | `[3, 1, 2].sort()`      | `[1, 2, 3]`    |
| `reverse()`    | Reverse in place                       | `[1, 2, 3].reverse()`   | `[3, 2, 1]`    |
| `clear()`      | Remove all items                       | `[1, 2].clear()`        | `[]`           |

These methods leave the list as it is and return a value:

| Method     | Description            | Example              | Returns  |
|------------|------------------------|----------------------|----------|
| `index(x)` | Index of first x       | `[1, 2, 3].index(2)` | `1`      |
| `count(x)` | Count occurrences of x | `[1, 2, 1].count(1)` | `2`      |
| `copy()`   | Shallow copy           | `[1, 2].copy()`      | `[1, 2]` |

> **Note: Keeping the original list**
>
> These return a new value without changing the original:
>
> - `sorted(numbers)` returns a new sorted list (vs `numbers.sort()` which sorts in-place)
> - `numbers[:]` creates a copy (vs assignment which creates a reference)
> - `reversed(numbers)` returns an iterator (vs `numbers.reverse()` which reverses in-place)
>
> **Common mistake**: Writing `numbers = numbers.sort()` will set `numbers` to `None` because `sort()` returns `None`!

## Removing Elements

Use `del` to remove an item at a given index without returning it (unlike `pop()`):

```python
numbers = [10, 20, 30, 40]
del numbers[1]
print(numbers)  # [10, 30, 40]

del numbers[-1]
print(numbers)  # [10, 30]
```

## Random Items

The `random` module works on lists too. `random.choice()` picks one item, and `random.shuffle()` puts the items in a
random order in place, so like `sort()` it returns `None`:

```python
import random

cards = ["A", "K", "Q", "J"]
print(random.choice(cards))  # One of the four cards

random.shuffle(cards)
print(cards)  # The same four cards, in a random order
```
