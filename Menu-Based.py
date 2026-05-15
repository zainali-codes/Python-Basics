#Menu-Based Mini Project

print("---Menu---"
      "\n1.Burger"
      "\n2.Pizza"
       "\n3.Pasta"
        "\n4.Soup")
choice= int(input("Enter your choice: "))
if choice==1:
    print("Burger price is 800. ")
elif choice==2:
    print("Pizza price is 1200.")
elif choice==3:
    print("Pasta price is 600.")
elif choice==4:
    print("Soup price is 500.")
else:
    print("Enter the valid choice.")

menu = {
    1: ("Burger", 800),
    2: ("Pizza", 1200),
    3: ("Pasta", 600),
    4: ("Soup", 500)
}

print("----- MENU -----")
for key, value in menu.items():
    print(f"{key}. {value[0]} - Rs.{value[1]}")

choice = int(input("\nEnter your choice (1-4): "))

if choice in menu:
    quantity = int(input("Enter quantity: "))
    item_name, price = menu[choice]
    total = price * quantity

    print("\n--- Bill ---")
    print("Item:", item_name)
    print("Price:", price)
    print("Quantity:", quantity)
    print("Total Bill:", total)
else:
    print("Invalid choice! Please select from the menu.")