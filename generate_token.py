from google_auth_oauthlib.flow import InstalledAppFlow
import pickle

SCOPES = ['https://www.googleapis.com/auth/youtube.upload']

flow = InstalledAppFlow.from_client_secrets_file('client_secrets.json', SCOPES)

# This opens your browser once to log into Google
creds = flow.run_local_server(port=0)

# Save the token for future use
with open('token.pickle', 'wb') as f:
    pickle.dump(creds, f)

print("✅ token.pickle created successfully!")
print("You will never need to log in again.")