from app.data.db import users
from app.models import User


class UserRepository:
    def __init__(self):
        pass

    def get_user_by_email(self, email):
        return users[email]

    def add_user(self, user: User):
        user = user.model_dump()
        users[user['email']] = user
        return True

    def delete_user(self, email):
        del users[email]
        return True

    def get_all_users(self):
        return users