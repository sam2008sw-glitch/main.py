def collect_points():
    points = []
    for i in range(10):
        result = input(f"skriv in poängerna{i + 1} av 10,")
        points.append(result)
    return points

print("du skrev in:")
for point in collect_points():
    print(point)


def collect_numbers():
    numbers = []
    for i in range(2):
        result = int(input(f"write in numbers{i + 1} av 2,"))
        numbers.append(result)
    return numbers


print("du skrev in:")
for points in collect_numbers():
    print(points)
