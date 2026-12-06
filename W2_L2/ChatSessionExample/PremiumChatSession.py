from ChatSession import ChatSession

class PremiumChatSession(ChatSession):
    def __init__(self, user, session_id, sub_type, msg_limit):
        super().__init__(user, session_id,)
        self.sub_type=sub_type
        self.msg_limit=msg_limit

    def  send_message(self,msg):
        if self.validate_msg(msg):
            if self.check_limit(self.msg_list,self.msg_limit):
                super().send_message(msg)
                print("***Limit checked and Message being added in premium***")
            else:
                print("Limit excedded you cannot send new messages. clear history or delete messages-------")
        else:
            print("Invalid message..")

    def edit_message(self,index, new_msg):
        if not self.msg_list:
                    print("Cannot update: The message list is empty.")
                    return None
        
        if 0<=(index-1) < len(self.msg_list):
                    if self.validate_msg(new_msg):
                        self.msg_list[index]=new_msg
                    else:
                        print("Please enter valid message")
        else:
             print("The msg at given index dosen't exits..")


    def show_premium_features(self):
        print("Premium features: edit sent msg, send photo for one view")

    def get_session_info(self):
        super().get_session_info()
        print(f"subscription type: {self.sub_type} \n msg_limit: {self.msg_limit}")


    @staticmethod
    def check_limit(msg_list,msg_limit):
        if(len(msg_list)<msg_limit):
            return True
        return False