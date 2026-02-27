import json

class Database:
    def insert(self, name, email, password, phone, sex, dob, languages_str, address):
        with open('users.json','r') as rf:
            users = json.load(rf)
        
        if email in users:
            return 0
        else:
            # Store all user data including new fields
            users[email] = {
                'name': name,
                'password': password,
                'phone': phone,
                'sex': sex,
                'dob': dob,
                'languages_known': languages_str,
                'address': address
            }

        with open('users.json','w') as wf:
            json.dump(users, wf, indent=4)
        return 1

    def search(self,email,password):
        with open('users.json','r') as rf:
            users = json.load(rf)
        
        if email in users:
            if users[email]['password'] == password:
                return 1
            else :
                return 0
        else:
            return 0