# TASKS:
# Q-1 : <p>Write a program named 'society_register.py' that asks for a flat number, owner name, month and maintenance amount in ₹, then appends one line such as A-101|Rohan Desai|Aug|1800 to 'payments.txt' using file mode 'a'. Enter 6 payments for invented flats across two different months. Hint: write() does not add a new line by itself, so end each line with \n, and call close() or the last lines may not be saved. Constraint: Use open() and close() only; do not use try/except.</p>
# ANS:


file = open("payments.txt", "a")

for i in range(6):
    flat_no = input("Enter flat number: ")
    owner = input("Enter owner name: ")
    month = input("Enter month: ")
    amount = input("Enter maintenance amount: ")

    file.write(flat_no + "|" + owner + "|" + month + "|" + amount + "\n")

file.close()

print("6 payments added successfully.")

