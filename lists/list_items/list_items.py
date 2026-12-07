def first_item(items: list):
    return items[0]


def mid_item(items: list):
    return items[len(items) // 2]


def last_item(items: list):
    return items[-1]


if __name__ == "__main__":
    items = [2, 3, 5, 7, 11]
    print(first_item(items))  # 2
    print(mid_item(items))  # 5
    print(last_item(items))  # 11
