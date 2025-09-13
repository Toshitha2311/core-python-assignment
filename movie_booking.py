def available(total, booked):
    return [seat for seat in range(1, total+1) if seat not in booked]

def book(booked, seat):
    if seat not in booked:
        booked.append(seat)
    else:
        print(f"Seat {seat} is already booked.")

def cancel(booked, seat):
    if seat in booked:
        booked.remove(seat)
    else:
        print(f"Seat {seat} was not booked.")

try:
    total_seats = int(input("Enter total number of seats: ").strip())
except ValueError:
    total_seats = 10
    print("Invalid input! Defaulting to 10 seats.")

booked_seats = []
print("Enter initially booked seats (type 'done' when finished):")
while True:
    entry = input("Booked seat: ").strip()
    if entry.lower() == "done":
        break
    if not entry:
        continue
    try:
        seat = int(entry)
        if 1 <= seat <= total_seats:
            booked_seats.append(seat)
        else:
            print(f"Seat number must be between 1 and {total_seats}.")
    except ValueError:
        print("Invalid input! Enter a number.")

try:
    book_seat = int(input("Enter seat number to book: ").strip())
    book(booked_seats, book_seat)
except ValueError:
    print("Invalid input for booking!")

try:
    cancel_seat = int(input("Enter seat number to cancel: ").strip())
    cancel(booked_seats, cancel_seat)
except ValueError:
    print("Invalid input for cancellation!")

print(f"Available seats: {available(total_seats, booked_seats)}")
