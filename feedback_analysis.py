def feedback(ratings):
    if not ratings:
        return 0
    positive = sum(1 for r in ratings if r >= 4)
    return round((positive/len(ratings))*100, 2)

ratings = []
print("Enter customer ratings (1-5). Type 'done' when finished:")

while True:
    entry = input("Rating: ").strip()
    if entry.lower() == "done":
        break
    if not entry:
        print("Empty input! Please enter a rating.")
        continue
    try:
        rating = int(entry)
        if rating < 1 or rating > 5:
            print("Invalid rating! Must be between 1 and 5.")
            continue
        ratings.append(rating)
    except ValueError:
        print("Invalid input! Enter a number between 1 and 5.")

print(f"Positive Feedback: {feedback(ratings)}%")
