
from User import User
from ChatSession import ChatSession
from PremiumChatSession import PremiumChatSession
from GroupChatSession import GroupChatSession
from EnterpriseChatSession import EnterpriseChatSession


# ==========================================
# 1. CREATE USERS
# ==========================================

user1 = User(101, "Anushri", "anu@gmail.com")
user2 = User(102, "Rahul", "rahul@gmail.com")
user3 = User(103, "Priya", "priya@gmail.com")
user4= User(104,"Suresh","suresh@gmail.com")

print("\n========== USER DETAILS ==========")
user1.display_user()
user2.display_user()
user1.get_email()
print(user1)


# ==========================================
# 2. BASIC CHAT SESSION
# ==========================================

print("\n========== BASIC CHAT SESSION ==========")

chat1 = ChatSession(user1, 1001)

chat1.send_message("Hey Rahul!")
chat1.send_message("How are you?")
chat1.send_message("I am learning Python OOP.")

print("-----all message are:")
chat1.display_messages()
print("----------")

print("Message count:", chat1.count_messages())
print("Session information:")
chat1.get_session_info()

print("\n=========CHAT SESSION 2====")
chat2 = ChatSession(user2, 1002)

chat2.send_message("Hi Anushri!")
chat2.send_message("I am good.How are you?")
chat2.send_message("Ohh that is great to hear!.")

print("-----all message are:")
chat2.display_messages()
print("----------")

print("Message count:", chat2.count_messages())
print("Session information:")
chat2.get_session_info()

print("-------------------------------------------------")

print("Total sessions:", ChatSession.cnt_total_session())


#Test delete
chat1.delete_message(2)
chat1.display_messages()

#Test clear
chat1.clear_history()

chat1.display_messages()


# ==========================================
# 3. PREMIUM CHAT SESSION
# ==========================================

print("\n========== PREMIUM CHAT SESSION ==========")

premium1 = PremiumChatSession(
    user2, 1002, "Gold", 5
)

premium1.send_message("Hello from premium!")
premium1.send_message("I can edit my messages.")
premium1.send_message("This is my third message.")

premium1.display_messages()

print("Message count:", premium1.count_messages())

# Edit the second message
premium1.edit_message(1, "Edited premium message!")

premium1.display_messages()

premium1.show_premium_features()

print("Premium session information:")
premium1.get_session_info()


# ==========================================
# 4. GROUP CHAT SESSION
# ==========================================

print("\n========== GROUP CHAT SESSION ==========")

group1 = GroupChatSession(
    user1, 1003, "Python Learners"
)

group1.add_member(user2,user1)
group1.add_member(user3,user1)
group1.add_member(user4,user2) #-----not permitted


group1.send_message("Welcome everyone!", user1)
group1.send_message("Happy to join!", user2)
group1.send_message("Hey Hi!",user4)        #-----cannot add since user4 not a member

group1.display_messages()

group1.remove_member(user2,user1)

print("Group information:")
group1.get_session_info()


# ==========================================
# 5. ENTERPRISE CHAT SESSION
# ==========================================

print("\n========== ENTERPRISE CHAT SESSION ==========")

enterprise1 = EnterpriseChatSession(
    user1,
    1004,
    "Enterprise Gold",
    100,
    "ABC Technologies",
    "Admin Anushri"
)

enterprise1.send_message("Welcome to the company chat!")
enterprise1.send_message("Project discussion starts today.")

enterprise1.show_premium_features()
enterprise1.show_enterprise_features()

print("Enterprise session information:")
enterprise1.get_session_info()

# ==========================================
# 6. TEST POLYMORPHISM
# ==========================================

print("\n========== POLYMORPHISM ==========")

sessions = [chat1, premium1, group1, enterprise1]

for session in sessions:
    session.get_session_info()




# ==========================================
# 7. TOTAL SESSION COUNT
# ==========================================

print("\nTotal sessions created:",
      ChatSession.cnt_total_session())

# ==========================================
# 8. MRO
# ==========================================

print("\nEnterprise MRO:")
print(EnterpriseChatSession.mro())
