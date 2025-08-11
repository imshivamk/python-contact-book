import json
from contact import Contact

class ContactBook:
    def __init__(self):
        self.contacts = []
        # // array of objects
        self.filename = 'contacts.json'
    
    def load_contacts(self):
        try:
            with open(self.filename, 'r') as file:
                data = json.load(file)
                
                """reloaded contacts"""
                reloaded_contacts = []
                for contact_dict in data:
                    new_contact = Contact(name=contact_dict['name'],
                                          phone=contact_dict['phone'],
                                          email=contact_dict['email'])
                    reloaded_contacts.append(new_contact)
                self.contacts = reloaded_contacts

                # python shorthand 
                # self.contacts = [Contact(**contact_data) for contact_data in data]
                # self.contacts = [Contact(...) for contact_dict in data]
        except FileNotFoundError:
            pass
        except json.JSONDecodeError:
            print(f"Warning: Couldn't decode '{self.filename}'. File maybe corrupted!~")
            self.contacts = []
        except IOError as e:
            print(f"Warning: Could not read from '{self.filename}': {e}. Starting with an empty list.")
            self.contacts = []



    def save_contacts(self):
        try:
            savedata = []
            for contact in self.contacts:
                savedata.append(contact.to_dict())

            with open(self.filename, 'w') as file:
                    # contacts_dict = []
                    json.dump(savedata, file, indent=4)
        except IOError as e:
            print(f"Error: Could not save contacts to '{self.filename}': {e}")

        # shorthand method
        # data_to_save = [Contact.to_dict() for contact in self.contacts]
    
    def add_contact(self, contact: Contact):
        self.contacts.append(contact)
        self.save_contacts()

    def view_contacts(self):
        if not self.contacts:
            print("The contact book is empty")
        else:
            print("\n--- Your contacts ---")
            for index, contact in enumerate(self.contacts,start=1):
                print(f"{index}. {contact}")
            print("---------------------")


    
    def search_contact(self, name_query: str) -> list:
        results = []
        
        for contact in self.contacts:
            if name_query.lower() in contact.name.lower():
                results.append(contact)

        return results
    
    def update_contact(self, identifer: int | str, new_name, new_phone, new_email) -> list:
        
        contact_to_update = None

        if(isinstance(identifer, int)):

            index = identifer - 1
            if index >= 0 or index < len(self.contacts):
                contact_to_update =  self.contacts[index]

        elif isinstance(identifer, str):
            for contact in self.contacts:
                if identifer.lower() == contact.name.lower():
                    contact_to_update = contact

        else:
            print("Enter the correct identifier")
        
        if contact_to_update:
            if new_name:
                contact_to_update.name = new_name
            if new_phone:
                contact_to_update.phone = new_phone
            if new_email:
                contact_to_update.email = new_email
            self.save_contacts()
            return True
        return False

    
    def delete_contact(self, identifer: int | str) -> list:
        
        contact_to_delete = None

        if(isinstance(identifer, int)):

            index = identifer - 1
            if index >= 0 or index < len(self.contacts):
                contact_to_delete =  self.contacts[index]

        elif isinstance(identifer, str):
            for contact in self.contacts:
                if identifer.lower() == contact.name.lower():
                    contact_to_delete = contact

        else:
            print("Enter the correct identifier")
        
        if contact_to_delete:
            self.contacts.remove(contact_to_delete)
            self.save_contacts()
            return True
        
        return False

        



