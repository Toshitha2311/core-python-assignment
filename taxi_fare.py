def fare(distance):
    base_fare = 50
    distance_fare = 10 * distance
    return base_fare + distance_fare

trips = []
print("Enter distances for trips (type 'done' when finished):")
while True:
    entry = input("Distance (km): ").strip()
    if entry.lower() == "done":
        break
    if not entry:
        print("Empty input! Please enter distance.")
        continue
    try:
        d = float(entry)
        if d < 0:
            print("Distance cannot be negative.")
            continue
        trips.append(d)
    except ValueError:
        print("Invalid input! Enter a number.")

total = 0
for i, di in enumerate(trips, 1):
    f = fare(di)
    total += f
    print(f"Trip {i}: ${f}")
print(f"Total Fare: ${total}")
