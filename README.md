# Task 9
## Contact Book CLI App

## Objective
Create a Command Line Interface(CLI) application in python to manage contacts like:
1. Add contact
2. View all contacts
3. Search contact
4. Delete a contact

## Tools
1. Python
2. JSON
3. OS module
4. VS Code

## Features:
1. Add a new contact:
name, phone, email
2. View all contacts
3. Search a contact by name
4. Delete a contact with confirmation
5. Persistent storage using JSON file

## How to run
1. Run the script 
```bash
python contact_book.py
```
## Output
Select Option:
1. Add Contacts
2. View All Contacts
3. Search Contact
4. Delete Contacts
5. Exit
Enter your choice(1-5): 2

 Contact List:
Name: Koushiki, Phone: 9111173151, Email: koushikiverma19@gmail.com   
Name: 5, Phone: 5, Email: 5        


 Select Option:
1. Add Contacts
2. View All Contacts
3. Search Contact
4. Delete Contacts
5. Exit
Enter your choice(1-5): 4
Enter name to delete:5
Are you sure you want to delete 5? (y/n):y
5's contact deleted successfully!

 Select Option:
1. Add Contacts
2. View All Contacts
3. Search Contact
4. Delete Contacts
5. Exit
Enter your choice(1-5): 3
Enter name to search:Koushiki

 Found contact:
 Name: Koushiki
 Phone: 9111173151
 Email: koushikiverma19@gmail.com