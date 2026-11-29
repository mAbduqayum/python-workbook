def is_perfect(n: int) -> bool:
    if n <= 1:
        return False

    proper_divisors = []
    for i in range(1, n):
        if n % i == 0:
            proper_divisors.append(i)
    return sum(proper_divisors) == n


if __name__ == "__main__":
    print(is_perfect(6))  # True (1 + 2 + 3 = 6)
    print(is_perfect(12))  # False
