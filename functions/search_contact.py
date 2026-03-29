def search_contact(contact_book):
    print('''
        Enter:
          1 for seaarching using phone number
          2 for searching using name
          3 for searching using email
          anything else for exiting this functionality
    ''')

    choice = int(input('> '))

    if choice == 1:
        phone_number_to_search = int(input('Enter phone number to search: '))

        if phone_number_to_search not in contact_book:
            print('This phone number is not present in the dictionary')
        else:
            print(phone_number_to_search, contact_book[phone_number_to_search].name, contact_book[phone_number_to_search].email)

    elif choice == 2:
        name_to_search = input('Enter name to search: ')
        count = 0
        for phone, contact in contact_book.items():
            if name_to_search.lower() in contact.name.lower():
                count += 1
                print(phone, contact.name, contact.email)
        
        if count == 0:
            print('No contact found with this name')

    elif choice == 3:
        email_to_search = input('Enter email to search: ')
        count = 0

        for phone, contact in contact_book.items():
            if email_to_search.lower() in contact.email.lower():
                count += 1
                print(phone, contact.name, contact.email)

        if count == 0:
            print('No contact found with this email')
    else:
        print('Exiting functionality')
