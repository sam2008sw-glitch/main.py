import data

ages = data.get_age()

print("Alla ålder:")

for age in ages:
    print(age)

print("Alla ålder gånger 2:")

for age in ages:
    print(age *2)

print("age över 35")

for age in ages:
    if age > 35:
        print(age)