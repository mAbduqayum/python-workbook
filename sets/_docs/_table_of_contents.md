# Table of Contents

```mermaid
mindmap
    root((Sets))
        Operations
            Union |
            Intersection &
            Difference -
            Symmetric ^
        Methods
            add
            remove
            discard
            pop
            clear
        Creation
            set literal
            set constructor
            frozenset
        Comparisons
            issubset
            issuperset
            isdisjoint
        Performance
            O#40;1#41; lookup
            Hash tables
            Unique elements
```

## Outcomes

- Create sets and frozen sets, and add, remove, or test membership in `O(1)` time
- Combine and compare sets with union, intersection, difference, and symmetric difference
- Check subset, superset, and disjoint relationships between collections
- Choose sets over lists for deduplication and fast lookups, avoiding common mutation pitfalls

## Recommended Reading Order

1. [`set_basics.md`](set_basics.md) - Creating sets, basic operations, when to use sets
2. [`set_operations.md`](set_operations.md) - Union, intersection, difference, symmetric difference
3. [`set_best_practices.md`](set_best_practices.md) - Performance, common patterns, pitfalls

## Practice Questions

### Beginner

1. [`set_operations`](../set_operations/set_operations.md)
2. [`distinct_words`](../distinct_words/distinct_words.md)

### Intermediate

1. [`remove_duplicate_letters`](../remove_duplicate_letters/remove_duplicate_letters.md)
2. [`find_missing_numbers`](../find_missing_numbers/find_missing_numbers.md)
3. [`pangram_checker`](../pangram_checker/pangram_checker.md)
4. [`isogram`](../isogram/isogram.md)
5. [`first_repeat`](../first_repeat/first_repeat.md)

### Advanced

1. [`longest_consecutive`](../longest_consecutive/longest_consecutive.md)
