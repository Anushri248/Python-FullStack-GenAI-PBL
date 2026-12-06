
from PremiumChatSession import PremiumChatSession

class EnterpriseChatSession(PremiumChatSession):
    def __init__(self, user, session_id, sub_type, msg_limit, company_name, admin_name):
        self.company_name=company_name
        self.admin_name=admin_name
        super().__init__(user, session_id, sub_type, msg_limit)

    def show_enterprise_features(self):
        print(f"comapany name: {self.company_name} ")

    def get_session_info(self):
        super().get_session_info()
        print(f"Company Name: {self.company_name} \n Admin name: {self.admin_name}")