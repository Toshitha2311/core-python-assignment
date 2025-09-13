def total(items):
    if not items:
        return 0
    total = sum(items.values())
    if len(items) > 5:
        total *= 0.9  
    return total

cart_items = {}
print("Enter items in the cart (format: ItemName Price). Type 'done' when finished:")

while True:
    entry = input("Item: ").strip()
    if entry.lower() == "done":
        break
    if not entry:
        print("Empty input! Please enter item name and price.")
        continue
    try:
        name, price = entry.split()
        price = float(price)
        cart_items[name] = price
    except ValueError:
        print("Invalid input! Please enter in format: ItemName Price")

total_price = total(cart_items)
print(f"Total Price: {total_price}")
