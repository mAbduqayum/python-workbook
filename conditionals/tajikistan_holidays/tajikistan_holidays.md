# Exercise: Tajikistan National Holidays

Write a program that reads a month (1-12) and day as integers and determines if the date corresponds to a fixed-date national holiday in Tajikistan.

## Tajikistan National Holidays Reference Table

| Date        | Holiday Name              |
|-------------|---------------------------|
| January 1   | New Year's Day            |
| March 8     | International Women's Day |
| March 21-24 | Navruz (Persian New Year) |
| May 1       | Labor Day                 |
| May 9       | Victory Day               |
| June 27     | National Unity Day        |
| September 9 | Independence Day          |
| November 6  | Constitution Day          |

## Variable Date Holidays (Islamic Calendar)

These Islamic calendar holidays change dates each year, so your program only checks the fixed-date holidays in the reference table.

| Holiday Name | Description                      |
|--------------|----------------------------------|
| Idi Ramazon  | End of Ramadan (Eid al-Fitr)     |
| Idi Qurbon   | Feast of Sacrifice (Eid al-Adha) |

## Examples

**Example 1:**

```
9
9
```

```
Independence Day
```

**Example 2:**

```
12
25
```

```
not a national holiday
```
