from ChatSession import ChatSession

class PremiumChatSession(ChatSession):
    def __init__(self,sub_type,**kwargs):
        super().__init__(**kwargs)
        self.sub_type=sub_type

    def send_message(self, msg):
        super().send_message(msg)
        print("Message being added in premium")


ch=PremiumChatSession(username="Anu248",sessionId=101,sub_type="Basic_pack")

ch.send_message("Hey Hi I am anushri!")
ch.send_message("How you doing!")
ch.send_message("I am happy to tell you that i got a job!248")

print("All messages are---------------->")
ch.display_messages()
print("count of messages---------------->",ch.count_messages())

ch.clear_history()
print("count of message after delete---------------->",ch.count_messages())


print("Ch2 created--------------")
ch2= ChatSession("ABC123",102)
ch2.send_message(" Hi I am ABC!")
ch2.send_message("I am fine")
ch2.send_message("ohh that is greate")

print("All messages are---------------->")
ch2.display_messages()
print("count of messages---------------->",ch2.count_messages())

ch2.clear_history()
print("count of message after delete---------------->",ch2.count_messages())


