contacts = []

while True:
    print("\n--- CONTACT BOOK MENU ---")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        email = input("Enter email: ")
        address = input("Enter address: ")

        contact = {"name": name, "phone": phone, "email": email, "address": address}
        contacts.append(contact)
        print("Contact added successfully!")

    elif choice == "2":
        if len(contacts) == 0:
            print("No contacts available.")
        else:
            print("\nContact List:")
            for i in range(len(contacts)):
                print(i + 1, ".", contacts[i]["name"], "-", contacts[i]["phone"])

    elif choice == "3":
        key = input("Enter name or phone number to search: ")
        found = False
        for c in contacts:
            if c["name"] == key or c["phone"] == key:
                print("\nContact Found:")
                print("Name:", c["name"])
                print("Phone:", c["phone"])
                print("Email:", c["email"])
                print("Address:", c["address"])
                found = True
        if not found:
            print("Contact not found.")

    elif choice == "4":
        name = input("Enter contact name to update: ")
        found = False
        for c in contacts:
            if c["name"] == name:
                print("Enter new details:")
                c["phone"] = input("New phone number: ")
                c["email"] = input("New email: ")
                c["address"] = input("New address: ")
                print("Contact updated successfully!")
                found = True
        if not found:
            print("Contact not found.")

    elif choice == "5":
        name = input("Enter contact name to delete: ")
        found = False
        for c in contacts:
            if c["name"] == name:
                contacts.remove(c)
                print("Contact deleted successfully!")
                found = True
                break
        if not found:
            print("Contact not found.")

    elif choice == "6":
        print("Exiting Contact Book...")
        break

    else:
        print("Invalid choice! Please enter 1 to 6.")
