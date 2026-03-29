from utils.Contact import Contact

def add_contact(contact_book):
    phone_number = int(input('Enter phone number: '))
        
    if phone_number in contact_book:
        print('This phone number is already present in the dictionary')
    else:
        name = input('Enter name of the contact: ')
        email = input('Enter email of the contact: ')

        newContact = Contact(name, email)

        contact_book[phone_number] = newContact

        print(f'New Contact added with values, phone_number: {phone_number}, name: {name}, email: {email}')
