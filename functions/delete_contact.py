def delete_contact(contact_book):
    phone_number = int(input('Enter phone number that you want to delete: '))

    if(phone_number not in contact_book):
        print('This contact is not present in the dictionary')
    else:
        del contact_book[phone_number]
        print('Contach successfully deleted')