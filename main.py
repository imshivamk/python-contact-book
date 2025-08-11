from contact import Contact
from contact_book import ContactBook

def print_menu():
    """display menu"""
    print("\n===== Contact Book Menu =====")
    print("1. View all contacts")
    print("2. Add a new contact")
    print("3. Search contact")
    print("4. Update a contact")
    print("5. Delete a contact")
    print("6. Exit")
    print("-------------------------------")



def is_valid_phone(phone_str : str) -> bool:
    allowed_chars = "+-() "
    for char in phone_str:
        if not char.isdigit() and char not in allowed_chars:
            return False
    return True

def is_valid_email(email_str: str) -> bool:
    if '@' in email_str and '.' in email_str and email_str.find('@') < email_str.rfind('.'):
        return True
    return False















def main():
    mybank = Bank()
    book = ContactBook()
    book.load_contacts()

    while True:
        print_menu()
        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            book.view_contacts()

        elif choice == "2":
            
            name = input("Enter name: ")

            while True:
                email = input("Enter email: ")
                if is_valid_email(email):
                    break
                else:
                    print("Invalid email~! use '@' and proper domain!")
            
            while True:
                phone = input(" Phone ")
                if is_valid_phone(phone):
                    break
                else:
                    print("invalid phone number~!")
            
            contact = Contact(name, phone, email)

            book.add_contact(contact)
            print(f"Contact '{name}' added successfully!")

        elif choice == "3":
            query = input("Enter name to search: ")
            results = book.search_contact(query)
            if results:
                print("\nSearch Results:")
                for idx, contact in enumerate(results, start=1):
                    print(f"{idx}. {contact}")
            else:
                print("No contact found with that name.")

        elif choice == "4":
            identifier = input("Enter contact number (from view) or exact name to update: ")
            
            # Try to convert to int if possible
            try:
                identifier = int(identifier)
            except ValueError:
                pass

            new_name = input("Enter new name (leave blank to keep same): ")
            while True:
                new_phone = input("Enter new phone (leave blank to keep same): ")
                if is_valid_phone(new_phone):
                    break
                else:
                    print("invalid number!")

            while True:
                new_email = input("Enter new email (leave blank to keep same): ")
                if is_valid_email(new_email):
                    break
                else:
                    print("Invalid email~! use '@' and proper domain!")

            if book.update_contact(identifier, new_name, new_phone, new_email):
                print("Contact updated successfully!")
            else:
                print("Contact not found.")

        elif choice == "5":
            identifier = input("Enter contact number (from view) or exact name to delete: ")

            try:
                identifier = int(identifier)
            except ValueError:
                pass

            if book.delete_contact(identifier):
                print("Contact deleted successfully!")
            else:
                print("Contact not found.")

        elif choice == "6":
            print("Exiting... Goodbye!")
            break

        else:
            print("Invalid choice! Please try again.")





if __name__ == "__main__":
    main()

