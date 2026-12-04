def main():
    with open("data.txt", "r", encoding="utf-8") as file:
        data = [int(line) for line in file if line.strip()]

    numbers = []
    quantity = []

    for i in data:
        if i in numbers:
            quantity[numbers.index(i)] += 1
        else:
            numbers.append(i)
            quantity.append(1)

    first_place = numbers[quantity.index(max(quantity))]
    numbers.pop(quantity.index(max(quantity)))
    quantity.pop(quantity.index(max(quantity)))

    second_place = numbers[quantity.index(max(quantity))]
    numbers.pop(quantity.index(max(quantity)))
    quantity.pop(quantity.index(max(quantity)))

    third_place = numbers[quantity.index(max(quantity))]
    numbers.pop(quantity.index(max(quantity)))
    quantity.pop(quantity.index(max(quantity)))

    result = first_place * second_place * third_place

    print(result)

if __name__ == "__main__":
    main()
