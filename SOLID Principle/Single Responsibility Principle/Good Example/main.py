"""Single Responsibility Principle (SRP)
Definition: A class should have only one reason to change, meaning it should do only one job or have only one responsibility.
Simple terms: "Don't make one class do everything. Each class should focus on one task only."
Example: A User class should only handle user-related data, while database operations should be handled by a separate UserRepository class.
"""

from user import User
from user_repository import UserRepository

user_ob = User("John Doe", 25, "john.doe@example.com")
user_ob.get_user_info()
rp = UserRepository("my_database", "my_user", "my_password")
rp.save_to_database(user_ob)
rp.delete_from_database(user_ob)