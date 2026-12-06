import re
import sys
class User:
    def __init__(self, user_id, username, email):
        self.user_id=user_id
        self.username=username
        if self.validate_email(email):
            self.__email=email
        else:
            print( "Please enter valid email..")
            sys.exit(0)

    def __str__(self):
        return f"<-------User All Deatils-----> \n UserId:{self.user_id} \n Username:{self.username} \n Email:{self.__email}"

    def display_user(self):
        print( f"User Profile-> \n UserId:{self.user_id} \n Username:{self.username}")

    def get_email(self):
        return self.__email

    @staticmethod
    def validate_email(email):
        pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
        if re.match(pattern,email):
            return True
        return False
        
