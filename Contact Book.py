#Contact Book

contact_book={
    "Zain": 31789

}
print("1.Add Contact\n"
      "2.Update/Remove Contact\n"
      "3.View Contact\n"
      "4.Exit\n")
choice= input("Enter your choice. (1-4): ")
if choice=="1":
    name= input("Enter the contact name: ")
    number= int(input("Enter the contact number: "))
    contact_book[name]= number
    print("Contact Added Successfully")
    print(contact_book)

elif choice=="2":
    name1= input("Enter the name you want ot remove: ")
    if name1 in contact_book:
        del contact_book[name1]
        print("Contact removed Successfully")
    else:
        print("Contact not Found.")
    print(contact_book)

elif choice=="3":
    print(contact_book)

elif choice=="4":
    print("Thank you for using the Contact Book. Goodbye!")