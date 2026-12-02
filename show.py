def get_temperatures(temperatures):
    temperatures = []
    for i in range(5):
        temperature = int(input(f"skriv in poängerna{i + 1} av 5,"))
        temperatures.append(temperature)

    print("du skrev in:")
    for temperature in temperatures:
        print(temperature)
    return temperatures


