def add_item(menu, item):
    menu.append(item)

def remove_item(menu, item):
    if item in menu:
        menu.remove(item)
    else:
        print(f"{item} does not exist in the menu.")

def check_item(menu, item):
    return f"{item} is available" if item in menu else f"{item} is not available"

menu = []
print("Enter initial menu items (type 'done' when finished):")
while True:
    entry = input("Menu item: ").strip()
    if entry.lower() == "done":
        break
    if entry:
        menu.append(entry)

add_item_input = input("Enter item to add: ").strip()
if add_item_input:
    add_item(menu, add_item_input)

remove_item_input = input("Enter item to remove: ").strip()
if remove_item_input:
    remove_item(menu, remove_item_input)

check_item_input = input("Enter item to check availability: ").strip()
if check_item_input:
    print(check_item(menu, check_item_input))

print(f"Updated menu: {menu}")
