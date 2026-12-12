
def write_summary():
    file = open("payments.txt", "r",encoding="utf-8")
    text = file.read()
    file.close()

    monthly_totals = {}

    lines = text.split("\n")

    for line in lines:
        if line != "":
            data = line.split("|")

            month = data[2]
            amount = int(data[3])

            if month in monthly_totals:
                monthly_totals[month] += amount
            else:
                monthly_totals[month] = amount

    file = open("summary.txt", "w",encoding="utf-8")

    for month, total in monthly_totals.items():
        file.write(f"{month}: ₹{total}\n")

    file.close()


write_summary()
