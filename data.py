def get_shopping_list():
    shopping_list = ["mjölk", "bröd", "ägg"]

    shopping_list.append("ost")
    shopping_list.append("smör")
    shopping_list.insert(1, "juice")
    shopping_list.remove("mjölk")
    removed_item = shopping_list.pop(1)
    print("bortagen:", removed_item)
    return shopping_list