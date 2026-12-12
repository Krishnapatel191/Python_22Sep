
def add_payment():
    flat = input("Enter Flat Number: ")
    owner = input("Enter Owner Name: ")
    month = input("Enter Month: ")
    amount = int(input("Enter Amount: "))

    file = open("payments.txt", "a")
    file.write(f"{flat}|{owner}|{month}|{amount}\n")
    file.close()

    print("Payment Added Successfully!")


def view_all():
    file = open("payments.txt", "r")
    text = file.read()
    file.close()

    total = 0

    print(f"{'Flat':<10} {'Owner':<17} {'Month':<9} {'Amount (₹)':>10}")
    print("-" * 55)

    lines = text.split("\n")

    for line in lines:
        if line != "":
            data = line.split("|")

            flat = data[0]
            owner = data[1]
            month = data[2]
            amount = int(data[3])

            print(f"{flat:<10} {owner:<17} {month:<9} {amount:>10}")

            total = total + amount

    print("-" * 55)
    print("Total Collected: ₹", total)


def write_summary():
    file = open("payments.txt", "r")
    text = file.read()
    file.close()

    total = 0

    summary = f"{'Flat':<10} {'Owner':<17} {'Month':<9} {'Amount (₹)':>10}\n"
    summary += "-" * 55 + "\n"

    lines = text.split("\n")

    for line in lines:
        if line != "":
            data = line.split("|")

            flat = data[0]
            owner = data[1]
            month = data[2]
            amount = int(data[3])

            summary += f"{flat:<10} {owner:<17} {month:<9} {amount:>10}\n"

            total = total + amount

    summary += "-" * 55 + "\n"
    summary += f"Total Collected: ₹ {total}\n"

    file = open("summary.txt", "w")
    file.write(summary)
    file.close()

    print("Summary Written Successfully!")


while True:
    print("\n===== Society Register Menu =====")
    print("1. Add Payment")
    print("2. View All")
    print("3. Write Summary")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_payment()

    elif choice == "2":
        view_all()

    elif choice == "3":
        write_summary()

    elif choice == "4":
        print("Exiting Society Register. Goodbye!")
        break

    else:
        print("Invalid Choice! Please Try Again.")
