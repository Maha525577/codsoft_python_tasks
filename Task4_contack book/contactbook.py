def contact_book():

    contacts = {}

    print("\nSimple Contact Book Application")
    print("--------------------------------")

    while True:
        print("\nSelect an option:")
        print("1 - Add Contact")
        print("2 - View All Contacts")
        print("3 - Search Contact")
        print("4 - Update Contact")
        print("5 - Delete Contact")
        print("6 - Exit")

        choice = input("Enter your choice: ")

        # Add Contact
        if choice == "1":
            name = input("Enter contact name: ").strip()
            phone = input("Enter phone number: ").strip()

            if name in contacts:
                print("Contact already exists.")
            else:
                contacts[name] = phone
                print("Contact added successfully.")

        # View Contacts
        elif choice == "2":
            if not contacts:
                print("No contacts available.")
            else:
                print("\nContact List:")
                for name, phone in contacts.items():
                    print(f"Name: {name} | Phone: {phone}")

        # Search Contact
        elif choice == "3":
            search_name = input("Enter name to search: ").strip()
            if search_name in contacts:
                print(f"Phone Number: {contacts[search_name]}")
            else:
                print("Contact not found.")

        # Update Contact
        elif choice == "4":
            update_name = input("Enter name to update: ").strip()
            if update_name in contacts:
                new_phone = input("Enter new phone number: ").strip()
                contacts[update_name] = new_phone
                print("Contact updated successfully.")
            else:
                print("Contact not found.")

        # Delete Contact
        elif choice == "5":
            delete_name = input("Enter name to delete: ").strip()
            if delete_name in contacts:
                del contacts[delete_name]
                print("Contact deleted successfully.")
            else:
                print("Contact not found.")

        # Exit
        elif choice == "6":
            print("Exiting Contact Book. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


contact_book()