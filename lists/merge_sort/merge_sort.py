def merge_sort(list1: list[int], list2: list[int]) -> list[int]:
    result = []
    i = 0
    j = 0

    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            result.append(list1[i])
            i += 1
        else:
            result.append(list2[j])
            j += 1

    result.extend(list1[i:])
    result.extend(list2[j:])
    return result


if __name__ == "__main__":
    print(merge_sort([2, 5, 11], [3, 7, 13]))  # [2, 3, 5, 7, 11, 13]
