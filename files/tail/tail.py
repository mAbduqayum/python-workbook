def tail(file_path: str, n: int = 10) -> None:
    if n <= 0:
        return
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    for line in lines[-n:]:
        print(line.rstrip("\n"))


if __name__ == "__main__":
    with open("poem.txt", "w") as f:
        f.write("Roses are red,\n")
        f.write("Violets are blue,\n")
        f.write("Python is great,\n")
        f.write("And so are you!\n")

    tail("poem.txt", 2)
    # Python is great,
    # And so are you!
