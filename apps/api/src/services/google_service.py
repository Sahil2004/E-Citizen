from nest.core import Injectable
from src.config.env import GOOGLE_CLIENT_ID, GOOGLE_PROJECT_ID, GOOGLE_REDIRECT_URI, GOOGLE_CLIENT_SECRET
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import Flow
from googleapiclient.discovery import build

@Injectable
class GoogleService:
    def __init__(self):
        self.SCOPES = ["https://www.googleapis.com/auth/admin.directory.user"]
        self.flow = Flow.from_client_config(
            {
                "web": {
                    "client_id": GOOGLE_CLIENT_ID,
                    "project_id": GOOGLE_PROJECT_ID,
                    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                    "token_uri": "https://oauth2.googleapis.com/token",
                    "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
                    "client_secret": GOOGLE_CLIENT_SECRET,
                }
            },
            scopes=self.SCOPES,
        )
        self.flow.redirect_uri = GOOGLE_REDIRECT_URI
    
    async def get_authorization_url(self, user_email: str) -> str:
        auth_url, _ = self.flow.authorization_url(
            prompt="consent",
            include_granted_scopes='true',
            login_hint=user_email,
            access_type="offline"
        )
        return auth_url

# def main():
#     """Shows basic usage of the Admin SDK Directory API.
#     Prints the emails and names of the first 10 users in the domain.
#     """
#     creds = None
#     # The file token.json stores the user's access and refresh tokens, and is
#     # created automatically when the authorization flow completes for the first
#     # time.
#     if os.path.exists("token.json"):
#       creds = Credentials.from_authorized_user_file("token.json", SCOPES)
#     # If there are no (valid) credentials available, let the user log in.
#     if not creds or not creds.valid:
#       if creds and creds.expired and creds.refresh_token:
#         creds.refresh(Request())
#       else:
#         flow = InstalledAppFlow.from_client_secrets_file(
#             "credentials.json", SCOPES
#         )
#         creds = flow.run_local_server(port=0)
#       # Save the credentials for the next run
#       with open("token.json", "w") as token:
#         token.write(creds.to_json())

#     service = build("admin", "directory_v1", credentials=creds)

#     # Call the Admin SDK Directory API
#     print("Getting the first 10 users in the domain")
#     results = (
#         service.users()
#         .list(customer="my_customer", maxResults=10, orderBy="email")
#         .execute()
#     )
#     users = results.get("users", [])

#     if not users:
#         print("No users in the domain.")
#     else:
#         print("Users:")
#         for user in users:
#             print(f"{user['primaryEmail']} ({user['name']['fullName']})")

# if __name__ == "__main__":
#   main()