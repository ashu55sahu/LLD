''' Bad Example as User class should not be responsible for
 saving and deleting user information from the database.
   It should only handle user-related data and behavior.'''

class User:
    def __init__(self, name ,age, email):
        self.name = name
        self.age = age
        self.email = email

    def get_user_info(self):
        return f"Name: {self.name}, Age: {self.age}, Email: {self.email}"

    def is_adult(self)-> bool:
        return self.age >= 18

    def save_to_database(self):
        # Code to save user information to the database
        print(f"Saved {self.name} to the database...")

    def delete_from_database(self):
        # Code to delete user information from the database
        print(f"Deleted {self.name} from the database...")
