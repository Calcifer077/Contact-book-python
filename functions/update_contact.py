def update_contact(contact_book):
    phone_number = int(input('Enter phone number which you want to update: '))

    if(phone_number not in contact_book):
        print('This phone number is not present in the dictionary')
    else:
        print('Original name: ' + contact_book[phone_number].name)
        print('Original email: ' + contact_book[phone_number].email)

        print("Don't write anything (just enter) if you don't want to update a particular field.")

        updated_name = input('Enter updated name: ')
        updated_email = input('Enter updated email: ')

        if len(updated_name) > 0: 
            contact_book[phone_number].name = updated_name
        
        if len(updated_email) > 0:
            contact_book[phone_number].email = updated_email

        print('Contact successfully updated')
