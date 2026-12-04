order = ['r', 'o', 'y', 'g', 'b', 'v']

def calculate_steps(data):
    steps = 0
    prev = "r"
    for next in data:
        if prev == next:
            steps += 6
        elif order.index(next) < order.index(prev):
            steps += (5 - order.index(prev) + 1 + order.index(next))
        else:
            steps += (order.index(next) - order.index(prev))
        prev = next
    return steps

if __name__ == "__main__":
    with open("data.txt", "r", encoding="utf-8") as f:
        data = list(f.read().strip())
    print(calculate_steps(data))
