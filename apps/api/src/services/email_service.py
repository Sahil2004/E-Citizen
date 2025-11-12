from nest.core.decorators.database import async_db_request_handler
from nest.core import Injectable
from src.config.config import config
from fastapi import status, HTTPException
import smtplib
from email.mime.text import MIMEText
from src.config.env import SERVER_EMAIL, SERVER_EMAIL_PASSWORD

@Injectable
class EmailService:
    def __init__(self):
        self.orm_config = config
        self.session = self.orm_config.get_session
    
    @async_db_request_handler
    async def send_email(self, to_email: str, subject: str, body: str) -> bool:
        self.message = MIMEText(body, "plain") # change to HTML if needed
        self.message['Subject'] = subject
        self.message['From'] = SERVER_EMAIL
        self.message['To'] = to_email
        try:
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server: # Use SMTP_SSL for port 465
                server.login(SERVER_EMAIL, SERVER_EMAIL_PASSWORD)
                server.sendmail(SERVER_EMAIL, to_email, self.message.as_string())
            print("Email sent successfully!")
        except Exception as e:
            err_msg = str(e)
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=err_msg)