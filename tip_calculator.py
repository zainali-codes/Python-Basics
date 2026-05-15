bill = int(input("Enter the amount of bill: "))

tax = int(input("Enter the tax: "))
tax1 = bill * tax / 100

choice = input("Do you want to give any tip? (yes/no): ").lower()

tip1 = 0   # default value

if choice == "yes":
    tip = float(input("Enter the tip: "))
    tip1 = bill * tip / 100

total_amount = bill + tax1 + tip1

print("Total amount:", total_amount)