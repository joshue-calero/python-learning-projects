# Imports
import json
from pathlib import Path

CONTACTS_FILE = Path("contacts.json")

# Load contacts in file
def load_contacts():
    if not CONTACT_FILE.exists():
        return []
    try:
        with open(CONTACTS_FILE, "r", encoding = "utf-8") as file:
            return json.load(file)
    except:
        return []

# Write contacts in file
def save_contacts(contacts: list[dict]) -> None:
    with open(CONTACTS_FILE, "w", encoding = "utf-8") as file:
        json.dump(contacts, file, indent = 4)


# Print saved contacts
def list_contacts(contacts: list[dict]) -> None:
    if contacts:
        for contact in contacts:
            print(f'{contact["name"]} | {contact["phone"]} | {contact["email"]}')
            
    else:
        print("There are no contacts.")
        
# Check if a contact already exists by phone
def phone_exists(contacts: list[dict], phone: str) -> bool:
    for contact in contacts:
        if contact["phone"] == phone.strip():
            return True
    return False

# Check if a contact already exist by email
def email_exists(contacts: list[dict], email: str) -> bool:
    for contact in contacts:
        if contact["email"] == email.strip().lower():
            return True
    return False

# Add a new contact
def add_contact(contacts: list[dict], name: str, phone: str, email: str) -> list[dict]:
    if email_exists(contacts, email):
        print("A contact with this email already exists.")
        return contacts
    
    if phone_exists(contacts, phone):
        print("A contact with this phone already exists.")
        return contacts
    
    new_contact = {
        "name": name.strip(),
        "phone": phone.strip(),
        "email": email.strip().lower()

    }
    
    contacts.append(new_contact)
    return contacts

# Main
def main() -> None:

    contacts = load_contacts()

    while True:
        print("\nContact Manager")
        print("1. List Contacts")
        print("2. Add Contact")
        print("3. Exit")
        
        option = input("Choose an option\n")

        if option == "1":
            list_contacts(contacts)

        elif option == "2":
            name = input("Name: ")
            phone = input("Phone: ")
            email = input("Email: ")
            contacts = add_contact(contacts, name, phone, email)
            save_contacts(contacts)
        
        elif option == "3":
            print("Goodbye")
            break
        else:
            print("Invalid option")

main()