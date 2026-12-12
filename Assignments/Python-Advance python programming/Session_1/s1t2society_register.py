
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
