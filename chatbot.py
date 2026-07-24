from google import genai
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

class AIChatBot:
    def __init__(self):
        self.chat = client.chats.create(
            model="gemini-3.6-flash"
        )

    def get_response(self, user_message):
        response = self.chat.send_message(user_message)
        return response.text