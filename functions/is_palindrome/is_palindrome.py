def is_palindrome(s: str) -> bool:
    left = 0
    right = len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True


if __name__ == "__main__":
    print(is_palindrome("racecar"))  # True
    print(is_palindrome("hello"))  # False
    print(is_palindrome("madam"))  # True
    print(is_palindrome("A"))  # True
    print(is_palindrome(""))  # True
    print(is_palindrome("noon"))  # True
    print(is_palindrome("abc"))  # False
