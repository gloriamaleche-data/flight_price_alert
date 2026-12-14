#============= Send WhatsApp message with Callmebot api
import os
import requests
from dotenv import load_dotenv

load_dotenv()

class NotificationManager2:
    def __init__(self):
        self.url = os.environ["CALLMEBOT_ENDPOINT"]
        self._api_key = os.environ["CALLMEBOT_KEY"]
        self._receiver = os.environ["RECEIVER"]

    def send_whatsapp(self, message):
        params = {
            "phone": self._receiver,
            "text": message,
            "apikey": self._api_key
        }
        response = requests.get(url=self.url, params=params)
        response.raise_for_status()
        return response.text

if __name__ == '__main__':
    notification = NotificationManager2()
    print(notification.send_whatsapp(message="Testing🙄!"))