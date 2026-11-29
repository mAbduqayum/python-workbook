def head(file_path: str, n: int = 10) -> None:
    with open(file_path, "r", encoding="utf-8") as f:
        count = 0
        for line in f:
            if count >= n:
                break
            print(line.rstrip("\n"))
            count += 1


if __name__ == "__main__":
    with open("poem.txt", "w") as f:
        f.write("Roses are red,\n")
        f.write("Violets are blue,\n")
        f.write("Python is great,\n")
        f.write("And so are you!\n")

    head("poem.txt", 2)
    # Roses are red,
    # Violets are blue,
