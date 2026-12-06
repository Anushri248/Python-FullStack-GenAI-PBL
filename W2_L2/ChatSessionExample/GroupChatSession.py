from ChatSession import ChatSession

class GroupChatSession(ChatSession):
  
    def __init__(self, user, session_id, group_name):
        super().__init__(user,session_id)
        self.owner=user
        self.group_name=group_name
        self.members=[user]
            

    def add_member(self,user,requested_by):
        if(requested_by != self.owner):
            print("only group admin can add members")
            return
        
        if user not in self.members:
            self.members.append(user)
            print(f"user {user.username} added succesffully.")
        else:
            print("user already exits....")

    def remove_member(self,user,requested_by):
        if(requested_by !=self.owner):
            print("Only grp admin can remove members")
            return
        
        if (user not in self.members):
            print("User not found..")
            return

        if(user is self.owner):
            print("Admin cannot be removed from grp!")
            return
        
        self.members.remove(user)
        print(f"User {user.username} removed successfully!")

    def send_message(self, msg,user):
        if user not in self.members:
            print("user not a grp member.Cannot send message")
            return
        
        print(user.username,":")
        super().send_message(msg)

    
    def get_session_info(self):
        super().get_session_info()
        print(f"group name: {self.group_name} \n member count: {len(self.members)}")