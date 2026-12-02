def collect_points():
    points = []
    for i in range(5):
        result = input(f"skriv in poängerna{i + 1} av 10,")
        points.append(result)
    return points

print("du skrev in:")
for point in collect_points():
    print(point)


def collect_numbers():
    numbers = []
    for i in range(2):
        result = int(input(f"write in number {i + 1} av 2: "))
        numbers.append(result)
    return numbers


print("du skrev in:")

print("summan:", sum(point))

sorted_values = sorted(point)
numbers = collect_numbers()

print("summan:", sum(numbers))

sorted_values = sorted(numbers)

print("sorterade tal:", sorted_values)