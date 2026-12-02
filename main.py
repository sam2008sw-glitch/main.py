names = ["erik", "peter", "sara", "ahmed",]
print(names)
names.remove("peter")
print(names)
removed_name = names.pop(1)

print("bortagett namn:", removed_name)
print("kvar i listan:", names)

import data

shopping_list = data.get_shopping_list()
print("inköpinglista:", shopping_list) 