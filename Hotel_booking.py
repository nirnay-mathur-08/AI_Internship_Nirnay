# System Data: Rooms, Prices, and Bookings
rooms = {
    101: {"type": "Single", "price": 50, "booked": False},
    102: {"type": "Single", "price": 50, "booked": False},
    201: {"type": "Double", "price": 80, "booked": False},
    202: {"type": "Double", "price": 80, "booked": False},
}

bookings = []


def view_rooms():
    print("\n--- Room Status ---")
    for room_num, details in rooms.items():
        status = "Booked" if details["booked"] else "Available"
        print(
            f"Room {room_num} ({details['type']}): ${details['price']}/night - {status}"
        )


def book_room():
    name = input("Enter customer name: ")
    try:
        room_num = int(input("Enter room number to book: "))
    except ValueError:
        print("Invalid input! Please enter a number.")
        return
    
    if room_num not in rooms:
        print("Room does not exist.")
        return

    if rooms[room_num]["booked"]:
        print("Sorry, this room is already booked!")
        return

    rooms[room_num]["booked"] = True
    booking = {"name": name, "room": room_num, "type": rooms[room_num]["type"]}
    bookings.append(booking)
    print(f"Success! Room {room_num} booked for {name}.")


def checkout_room():
    try:
        room_num = int(input("Enter room number to check out: "))
    except ValueError:
        print("Invalid input! Please enter a number.")
        return

    if room_num not in rooms:
        print("Room does not exist.")
        return

    if not rooms[room_num]["booked"]:
        print("This room is already available!")
        return

    rooms[room_num]["booked"] = False

    global bookings
    bookings = [b for b in bookings if b["room"] != room_num]

    print(f"Success! Room {room_num} has been checked out and is now available.")


def view_bookings():
    print("\n--- All Bookings ---")
    if not bookings:
        print("No bookings yet.")
        return

    for b in bookings:
        print(f"Customer: {b['name']} | Room: {b['room']} ({b['type']})")


def main():
    while True:
        print("\n=== HOTEL BOOKING SYSTEM ===")
        print("1. View Rooms")
        print("2. Book a Room")
        print("3. Check-out Room")
        print("4. View Bookings")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            view_rooms()
        elif choice == "2":
            book_room()
        elif choice == "3":
            checkout_room()
        elif choice == "4":
            view_bookings()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")


if __name__ == "__main__":
    main()