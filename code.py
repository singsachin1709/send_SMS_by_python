from twilio.rest import Client

# Twilio credentials
account_sid = "your_account_sid"
auth_token = "your_auth_token"

client = Client(account_sid, auth_token)

message = client.messages.create(
    body="Hello 🚀 This is a test SMS from Python!",
    from_="+1234567890",   # your Twilio number
    to="+919876543210"     # recipient’s number
)

print("✅ SMS sent! SID:", message.sid)
