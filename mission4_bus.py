# Mission 4: Bus Ticket Counter

total_seats = 40
available_seats = 40

ticket_price = 800
tickets_sold = 0
total_income = 0

while True:
    print("\n========== BUS COUNTER ==========")
    print("1. Buy Tickets")
    print("2. Show Available Seats")
    print("3. Today's Summary")
    print("4. Close Counter")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        ticket_text = input("Enter number of tickets: ")

        if not ticket_text.isdigit():
            print("Please enter a valid number.")
            continue

        ticket_count = int(ticket_text)

        if ticket_count <= 0:
            print("Enter a positive number of tickets.")
        elif ticket_count > available_seats:
            print(f"Sorry, only {available_seats} seats are available.")
        else:
            passenger_type = input(
                "Passenger type (general/student/child): "
            ).lower().strip()

            if passenger_type == "general":
                price = ticket_price
            elif passenger_type == "student":
                price = ticket_price - (ticket_price * 0.20)
            elif passenger_type == "child":
                price = ticket_price - (ticket_price * 0.50)
            else:
                print("Invalid passenger type.")
                continue

            total_price = ticket_count * price

            # Give an additional 100-taka discount for groups of at least five.
            if ticket_count >= 5:
                total_price -= 100

            available_seats -= ticket_count
            tickets_sold += ticket_count
            total_income += total_price

            print("\n========== TICKET RECEIPT ==========")
            print("Route: Dhaka -> Chittagong")
            print(f"Passenger Type: {passenger_type}")
            print(f"Number of Tickets: {ticket_count}")
            print(f"Total Price: Tk. {total_price:.2f}")
            print(f"Available Seats: {available_seats}")
            print("====================================")

            if available_seats == 0:
                print("হাউসফুল! 🎉")

    elif choice == "2":
        print(f"Available Seats: {available_seats}")

    elif choice == "3":
        print("\n========== TODAY'S SUMMARY ==========")
        print(f"Tickets Sold: {tickets_sold}")
        print(f"Total Income: Tk. {total_income:.2f}")
        print(f"Available Seats: {available_seats}")
        print("=====================================")

    elif choice == "4":
        print("\n========== FINAL SUMMARY ==========")
        print(f"Total Tickets Sold: {tickets_sold}")
        print(f"Total Income: Tk. {total_income:.2f}")
        print(f"Remaining Seats: {available_seats}")
        print("Counter Closed. Thank You!")
        break

    else:
        print("সঠিক অপশন দিন")
