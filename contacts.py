'''
Jake
IS 303 - A05

Contact List
keeps track of a bunch of contacts and lets u search and group them

Inputs:
- contacts are hardcoded for the demo (name, phone, email, group)

Processes:
- Contact class: stores name, phone, email, group. Can show itself as a string and check if its in a group
- AddressBook class: holds a list of Contact objects. Can add a contact, search by name, list everyone in a group, count contacts, and show the whole book

Outputs:
- prints the whole address book, search result, group list, and total contacts
'''


class Contact:
    def __init__(self, name, phone, email, group):
        self.name = name
        self.phone = phone
        self.email = email
        self.group = group

    def is_in_group(self, group_name):
        if self.group.lower() == group_name.lower():
            return True
        else:
            return False

    def __str__(self):
        return f"{self.name} | {self.phone} | {self.email} | ({self.group})"


class AddressBook:
    def __init__(self, name):
        self.name = name
        self.contacts = []

    def add_contact(self, contact):
        self.contacts.append(contact)

    def search_by_name(self, search_name):
        for c in self.contacts:
            if c.name.lower() == search_name.lower():
                return c
        return None

    def list_by_group(self, group_name):
        in_group = []
        for c in self.contacts:
            if c.is_in_group(group_name):
                in_group.append(c)
        return in_group

    def count_contacts(self):
        count = 0
        for c in self.contacts:
            count = count + 1
        return count

    def __str__(self):
        header = f"--- {self.name} ({self.count_contacts()} contacts) ---"
        contact_list = ""
        for c in self.contacts:
            contact_list = contact_list + f"\n  - {c}"
        return header + contact_list


book = AddressBook("My Contacts")

book.add_contact(Contact("Jake Smith", "208-555-0142", "jake@email.com", "Family"))
book.add_contact(Contact("Sarah Lee", "801-555-0199", "sarah@email.com", "Work"))
book.add_contact(Contact("Mike Johnson", "208-555-0177", "mike@email.com", "Family"))
book.add_contact(Contact("Emma Davis", "801-555-0123", "emma@email.com", "School"))
book.add_contact(Contact("Travis Brown", "208-555-0166", "travis@email.com", "Work"))

print(book)

print("")
print("--- Search ---")
found = book.search_by_name("Sarah Lee")
if found != None:
    print(f"Found: {found}")
else:
    print("Couldnt find that contact")

print("")
print("--- Family group ---")
family = book.list_by_group("Family")
for c in family:
    print(f"  - {c}")

print("")
print(f"Total contacts: {book.count_contacts()}")
