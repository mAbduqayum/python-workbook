# Table of Contents

```mermaid
mindmap
    root((Files))
        Reading
            open with r
            read
            readline
            readlines
        Writing
            open with w
            write
            writelines
        Appending
            open with a
        Context Manager
            with statement
            automatic close
        Processing
            line by line
            word counting
            searching
            filtering
        Encoding
            UTF-8
            encoding argument
            str vs bytes
```

## Outcomes

- Open files safely with `with` statements using read, write, and append modes
- Read files whole or line by line, and write or append text back to disk
- Process text files to count, filter, search, redact, and cross-reference data across files
- Explain how UTF-8 encodes Unicode text into bytes and handle encoding errors cleanly

## Recommended Reading Order

1. [`file_basics.md`](file_basics.md) - Opening, reading, writing, and context managers
2. [`utf8_encoding.md`](utf8_encoding.md) - Text encodings, UTF-8, and bytes vs strings

## Practice Questions

### Beginner (Reading & Writing)

1. [`read_file_content`](../read_file_content/read_file_content.md) - Read entire file as string
2. [`count_lines`](../count_lines/count_lines.md) - Count number of lines
3. [`write_lines`](../write_lines/write_lines.md) - Write list of lines to file
4. [`append_line`](../append_line/append_line.md) - Append single line to file
5. [`head`](../head/head.md) - Print first n lines
6. [`tail`](../tail/tail.md) - Print last n lines

### Intermediate (Text Processing)

1. [`count_words`](../count_words/count_words.md) - Count total words in file
2. [`vocabulary_size`](../vocabulary_size/vocabulary_size.md) - Count different words in file
3. [`find_longest_word`](../find_longest_word/find_longest_word.md) - Find longest word
4. [`word_frequency`](../word_frequency/word_frequency.md) - Count word occurrences
5. [`search_lines`](../search_lines/search_lines.md) - Find lines containing search term
6. [`remove_blank_lines`](../remove_blank_lines/remove_blank_lines.md) - Copy file without blank lines
7. [`merge_files`](../merge_files/merge_files.md) - Merge multiple files into one
8. [`letter_frequency`](../letter_frequency/letter_frequency.md) - Count letter occurrences
9. [`remove_comments`](../remove_comments/remove_comments.md) - Strip Python comment lines
10. [`find_repeated_words`](../find_repeated_words/find_repeated_words.md) - Detect consecutive duplicates
11. [`six_vowel_words`](../six_vowel_words/six_vowel_words.md) - Find words with AEIOUY in order

### Advanced (Multi-file & Analysis)

1. [`spell_checker`](../spell_checker/spell_checker.md) - Check spelling against dictionary
2. [`redact_text`](../redact_text/redact_text.md) - Replace sensitive words with asterisks
3. [`find_missing_comments`](../find_missing_comments/find_missing_comments.md) - Find uncommented functions
4. [`element_lookup`](../element_lookup/element_lookup.md) - Look up chemical elements from data file
