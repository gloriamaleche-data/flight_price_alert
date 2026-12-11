import os
from dotenv import load_dotenv
from twilio.rest import Client

load_dotenv()

class NotificationManager:
    def __init__(self):
        self.api_key = os.environ["TWILIO_API_KEY_SID"]
        self.api_secret = os.environ["TWILIO_API_SECRET"]
        self.account_sid = os.environ["TWILIO_ACCOUNT_SID"]
        self.sender = os.environ["SENDER"]
        self.receiver = os.environ["RECEIVER"]
        self.client = Client(self.api_key, self.api_secret, self.account_sid)

    def send_notification(self, notification):
        message = self.client.messages.create(
            body= notification,
            from_= self.sender,
            to= self.receiver
        )
        return message.status