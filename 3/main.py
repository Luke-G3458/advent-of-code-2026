with open("data.txt", "r", encoding="utf-8") as file:
    data = [list(line.strip()) for line in file.read().splitlines()]

score = 0

for row in range(len(data)):
    for col1 in range(len(data[row])):
        if data[row][col1] == "#":
            for col2 in range(len(data[row]) - col1 - 1):
                if (
                    len(data) >= row + col2 + 2
                    and data[row][col1 + col2 + 1] == "#"
                    and data[row + col2 + 1][col1] == "#"
                    and data[row + col2 + 1][col1 + col2 + 1] == "#"
                ):
                    score += 1

print(score)
