#============= Send Email message with smtplib=========
import os
import requests
import smtplib
from dotenv import load_dotenv

load_dotenv()

class NotificationManager2:
    def __init__(self):
        self.url = os.environ["CALLMEBOT_ENDPOINT"]
        self._api_key = os.environ["CALLMEBOT_KEY"]
        self._receiver = os.environ["RECEIVER"]
        self._app_password = os.environ["APP_PASSWORD"]
        self._smtp_address = os.environ["SMTP_ADDRESS"]
        self._my_address = os.environ["MY_ADDRESS"]

    def send_whatsapp(self, message):
        params = {
            "phone": self._receiver,
            "text": message,
            "apikey": self._api_key
        }
        response = requests.get(url=self.url, params=params)
        response.raise_for_status()
        return response.text

    def get_my_address(self):
        return self._my_address

    def send_email(self, email_address, message):
        connection = smtplib.SMTP(self._smtp_address)
        connection.starttls()
        connection.login(user=self._my_address, password=self._app_password)
        connection.sendmail(from_addr=self._my_address, to_addrs=email_address, msg=message)
        connection.close()

if __name__ == '__main__':
    notification = NotificationManager2()
    notification.send_email(email_address=notification.get_my_address(), message="Testing!")