from User import User

class ChatSession:
    platform_name="Whatsapp"
    total_session=0

    def __init__(self, user, session_id):
        self.owner=user
        self.__sessionId=session_id
        self.msg_list=[]   
        ChatSession.total_session+=1   
        self.user=user

    def send_message(self,msg):
        if self.validate_msg(msg):
            self.msg_list.append(msg)
            print("new message added...",msg)
        else:
            print("message cannot be empty try enter some content")

    def display_messages(self):       
        if not self.msg_list:
            print("No message to display...")
            return
         
        for i in range(0,len(self.msg_list)):
            print((i+1),"-",self.msg_list[i],end="\n")

    def count_messages(self):
        return len(self.msg_list)
    
    def delete_message(self,index):
        if not self.msg_list:
            print("Cannot delete: The message list is empty.")
            return None

        if 0<=(index-1) < len(self.msg_list):
            removed_item=self.msg_list.pop(index-1)
            return removed_item

        else:
            print(f"Invalid index number. Please enter between 1 and {len(self.msg_list)}")
            return None
        
    def clear_history(self):
        self.msg_list.clear()

    def get_session_info(self):
        print (f"\n session id:{self.__sessionId}, \n owner username:{self.owner.username} \n platform name: {self.platform_name} \n message count: {len(self.msg_list)}")
    
    def __str__(self):
        return (f"platform name:{self.platform_name} , total_session: {ChatSession.total_session} , session_id: {self.__sessionId}")

   
    @classmethod
    def cnt_total_session(cls):
        return ChatSession.total_session

    @staticmethod
    def validate_msg(msg):
        if msg.strip()=='' :
             return False
        return True
