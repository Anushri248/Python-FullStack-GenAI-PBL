class ChatSession:
    platform_name="Whatsapp"
    total_session=0

    def __init__(self,username,sessionId):
        self.username=username
        self.__sessionId=sessionId
        self.msg_list=[]
        print("Username=",self.username)
      

    def send_message(self,msg):
        if self.validate_msg(msg):
            self.msg_list.append(msg)
            print("new message added...",msg)
        else:
            print("message cannot be empty try enter some content")

    def display_messages(self):        
        for msg in self.msg_list:
            print(msg,end="\n")

    def count_messages(self):
        return len(self.msg_list)

    def clear_history(self):
        self.msg_list.clear()

    @classmethod
    def Cnt_total_session(self):
        return self.total_session

    @staticmethod
    def validate_msg(msg):
        if msg.strip()!='' :
             return True


# ch= ChatSession("Anu248",101)
# ch.send_message("Hey Hi I am anushri!")
# ch.send_message("How you doing!")
# ch.send_message("I am happy to tell you that i got a job!248")

# print("All messages are---------------->")
# ch.display_messages()
# print("count of messages---------------->",ch.count_messages())

# ch.clear_history()
# print("count of message after delete---------------->",ch.count_messages())


# print("Ch2 created--------------")
# ch2= ChatSession("ABC123",102)
# ch2.send_message(" Hi I am ABC!")
# ch2.send_message("I am fine")
# ch2.send_message("ohh that is greate")

# print("All messages are---------------->")
# ch2.display_messages()
# print("count of messages---------------->",ch2.count_messages())

# ch2.clear_history()
# print("count of message after delete---------------->",ch2.count_messages())


