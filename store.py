import json

class Contact:
    def __init__(self, name, email):
        self.name = name
        self.email = email

dict = {}

# dict[0] = Contact('mahesh', 'mahesh@mail.com')
# dict[1] = Contact('ABS', 'abs@mail.com')
# dict[2] = Contact('Adre', 'adre@mail.com')
# dict[2] = Contact('vde', 'vcde@mail.com')

# to_be_saved_data = {
#     key: value.__dict__ for key, value in dict.items()
# }

# with open('contact.json', 'w') as f:
#     json.dump(to_be_saved_data, f, indent=4)

with open('contact.json', 'r') as f:
    loaded_data = json.load(f)

dict = {
    int(key): Contact(**value) for key, value in loaded_data.items()
}

for phone, contact in dict.items():
    print(phone, contact.name, contact.email)