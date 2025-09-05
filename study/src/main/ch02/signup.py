from src.main.ch02.db import UserTable
from src.main.ch02.user import User

def signup(username, password, email):
    if UserTable.findByUsername(username) is not None:  # is not = !=
        print("Username already exists")
        return
    newUser = User(username, password, email)
    UserTable.insertUser(newUser)
    pass