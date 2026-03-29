# need a way to add, delete, search contacts

# what will contact look like
# contact -> name, phone number, email
# can search using name, phone number, email

# use classes
import random
import json

from functions.add_contact import add_contact
from functions.delete_contact import delete_contact
from functions.print_contacts import print_contacts
from functions.search_contact import search_contact
from functions.update_contact import update_contact

from utils.Contact import Contact

first_names = ["John", "Jane", "Michael", "Emily", "Chris", "Sarah"]
last_names = ["Doe", "Smith", "Johnson", "Williams", "Brown", "Jones"]

def random_name():
    # Randomly select a first name and a last name
    first = random.choice(first_names)
    last = random.choice(last_names)
    # Combine them into a full name
    full_name = f"{first} {last}"
    return full_name

def random_email(name):
    domains = ["gmail.com", "yahoo.com", "outlook.com"]

    # first find the index where there is space
    # then join the string there
    
    # Be default splits by whitespace
    splitted_string = name.split()

    name_for_email = splitted_string[0] + splitted_string[1]

    return name_for_email + '@' + random.choice(domains)

def random_phone():
    return random.randint(1000000000, 9999999999)

with open('contacts.json', 'r') as f:
    loaded_data = json.load(f)

contact_book = {
    int(key): Contact(**value) for key, value in loaded_data.items()
}

# generate 50 random contacts
# for _ in range(50):
#     name = random_name()
#     email = random_email(name)
#     phone = int(random_phone())
    
#     contact_book[phone] = Contact(name, email)

# print result

def print_guide():
    print('''Enter your choice:
        --add: Add
        --read: Read
        --update: Update
        --delete: Delete
        --search: Search
        --help: Guide
        --quit: quit
    ''')

print('''
This is a simple contact book application.
There are some predefined contacts in the application.
You can read, add, update, delete those contacts. 
You can't update your phone number.
''')
print_guide()

def save_data():
    to_be_saved_data = {
        key: value.__dict__ for key, value in contact_book.items()
    }

    with open('contacts.json', 'w') as f:
        json.dump(to_be_saved_data, f, indent=4)

# Now we need to read arguments
while(True): 
    command = input('> ')

    if command == '--add':
        add_contact(contact_book)
            
    elif command == '--read':
        print_contacts(contact_book)
    elif command == '--update':
        update_contact(contact_book)
    elif command == '--delete':
        delete_contact(contact_book)
    elif command == '--search':
        search_contact(contact_book)
    elif command == '--help':
        print_guide()
    elif command == '--quit':
        print('quit')
        break
    else:
        print('Invalid command')

save_data()

print('''
Thanks for using this application.
''')
