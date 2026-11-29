# Exercise: Frequency to Name

Write a program that classifies electromagnetic radiation based on its frequency, read as an integer in Hz.

## Electromagnetic Radiation Classifications

| Name              | Frequency Range (Hz)                   |
|-------------------|----------------------------------------|
| radio waves       | Less than `3 × 10⁹`                    |
| microwaves        | `3 × 10⁹` to less than `3 × 10¹²`      |
| infrared light    | `3 × 10¹²` to less than `4.3 × 10¹⁴`   |
| visible light     | `4.3 × 10¹⁴` to less than `7.5 × 10¹⁴` |
| ultraviolet light | `7.5 × 10¹⁴` to less than `3 × 10¹⁷`   |
| X-rays            | `3 × 10¹⁷` to less than `3 × 10¹⁹`     |
| gamma rays        | `3 × 10¹⁹` or more                     |

## Examples

**Example 1:**

```
1000000000
```

```
radio waves
```
