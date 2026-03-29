def print_contacts(contact_book):
    for phone, contact in contact_book.items():
        print(phone, contact.name, contact.email)