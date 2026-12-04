order = ['r', 'o', 'y', 'g', 'b', 'v']

def rearrange_and_calculate_steps(data):
    count = {}

    for i in data:
        count[i] = count.get(i, 0) + 1

    steps = (
        count.get('r', 0) * 6 + 5 +
        (count.get('v', 0) - 1) * 6 + 5 +
        (count.get('b', 0) - 1) * 6 + 5 +
        (count.get('g', 0) - 1) * 6 + 5 +
        (count.get('y', 0) - 1) * 6 + 5 +
        (count.get('o', 0) - 1) * 6)

    return steps

if __name__ == "__main__":
    with open("data.txt", "r", encoding="utf-8") as f:
        data = list(f.read())

    print(rearrange_and_calculate_steps(data))
