# Mission 2: ATM Machine

balance = 25000
correct_pin = "1234"
attempts = 0

# Check the PIN. The user gets a maximum of three attempts.
while attempts < 3:
    pin = input("Enter your PIN: ")

    if pin == correct_pin:
        print("\nPIN correct! Welcome.")
        break
    else:
        attempts += 1
        remaining = 3 - attempts

        if remaining > 0:
            print(f"Wrong PIN! {remaining} attempts left.")
        else:
            print("আপনার কার্ড আটকে গেছে 🔒")

# Continue only when the PIN was entered correctly.
if attempts < 3:
    while True:
        print("\n========== ATM MENU ==========")
        print(f"Available Balance: Tk. {balance}")

        amount_text = input("Enter withdrawal amount: ")

        if not amount_text.isdigit():
            print("Please enter a valid amount.")
            continue

        amount = int(amount_text)

        if amount == 0:
            print("Transaction cancelled.")
            break
        elif amount % 500 != 0:
            print("৳500-এর গুণিতক দিন")
            continue
        elif amount > 20000:
            print("একবারে সর্বোচ্চ ৳20,000")
            continue
        elif amount > balance:
            print("Insufficient balance.")
            continue
        else:
            # Calculate the number of notes, using as many 1000-taka notes as possible.
            notes_1000 = amount // 1000
            remaining = amount % 1000
            notes_500 = remaining // 500

            balance = balance - amount

            print("\n========== ATM RECEIPT ==========")
            print(f"Withdrawn Amount: Tk. {amount}")
            print(f"1000 Taka Notes: {notes_1000}")
            print(f"500 Taka Notes: {notes_500}")
            print(f"Remaining Balance: Tk. {balance}")
            print("=================================")

            another = input("\nAnother transaction? (y/n): ")

            if another.lower() == "y":
                continue
            else:
                print("Thank you for using our ATM.")
                break
