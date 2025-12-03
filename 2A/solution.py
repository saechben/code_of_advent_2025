from pathlib import Path


def solution(data_path: Path = "2/data.txt"):
    with open(data_path, "r", encoding="utf-8") as file:
        data = [line.rstrip("\n") for line in file]

    current = 50
    hits = 0  

    for line in data:
        direction, amount = line[0], int(line[1:])

        if direction == "R":
            first_zero = 100 - current if current else 100
            if amount >= first_zero:
                hits += 1 + (amount - first_zero) // 100
            current = (current + amount) % 100
        else:
            first_zero = current if current else 100
            if amount >= first_zero:
                hits += 1 + (amount - first_zero) // 100
            current = (current - amount) % 100

    print(hits)


if __name__ == "__main__":
    solution()
