#Task 9
#Contact Book CLI App 
import json
import os
contact_file = "contacts.json"

#load existing contacts from JSON file
def load_contacts():
    if os.path.exists(contact_file):
        with open(contact_file, "r") as file:
            return json.load(file)
    return {}

#save contacts to JSON file
def save_contacts(contacts):
    with open(contact_file, "w") as file:
        json.dump(contacts, file, indent = 4)

def add_contact(contacts):
    name = input("Enter contact name:").strip().capitalize()
    phone = input("Enter phone number:").strip()
    email = input("Enter email :").strip()

    if name in contacts:
        print("Contact already exists!")
    else:
        contacts[name] = {"Phone": phone, "Email" : email}
        save_contacts(contacts)
        print(f"{name}'s contact saved successfully!")

#view contacts
def view_contacts(contacts):
    if not contacts:
        print("No contacts found")
        return
    print("\n Contact List:")
    for name, info in contacts.items():
        print(f"Name: {name}, Phone: {info['Phone']}, Email: {info['Email']}")
    print()

#search a contact
def search_contact(contacts):
    query = input("Enter name to search:").strip().capitalize()
    if query in contacts:
        info = contacts[query]
        print(f"\n Found contact: \n Name: {query} \n Phone: {info['Phone']} \n Email: {info['Email']}\n")
    else:
        print("Contact Not Found")
    
#delete a contact
def delete_contact(contacts):
    name = input("Enter name to delete:").strip().capitalize()
    if name in contacts:
        confirm = input(f"Are you sure you want to delete {name}? (y/n):").lower()
        if confirm == 'y':
            del contacts[name]
            save_contacts(contacts)
            print(f"{name}'s contact deleted successfully!")
        else:
            print("Contact not found")

#main function
def main():
    contacts = load_contacts()
    print("Welcome to Contact Book CLI App")
    while True:
        print("\n Select Option:")
        print("1. Add Contacts")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Delete Contacts")
        print("5. Exit")
        choice = input("Enter your choice(1-5): ").strip()
        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            print("Exiting Contact Book")
            break
        else:
            print("Invalid choice! Please enter a valid value")

if __name__ =="__main__":
    main()