from pathlib import Path


def solution(data_path: Path = "1/data.txt"):
    with open(data_path, "r", encoding="utf-8") as file:
        data = [line.rstrip("\n") for line in file]
    current = 50
    hits = 0  # count only after performing a rotation

    for line in data:
        direction, amount = line[0], int(line[1:])

        if direction == "R":
            current = (current + amount) % 100
        else:
            current = (current - amount) % 100

        if current == 0:
            hits += 1

    print(hits)
if __name__ == "__main__":
    solution()
