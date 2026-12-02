from email.message import EmailMessage
import getpass
import smtplib
import ssl

print("=== PYTHON EMAIL SYSTEM ===")

# 1. Take login details from the user
# sender_email = input("Enter your Gmail address: ")
sender_email = "pcusersonly01@gmail.com"
# app_password = getpass.getpass("Enter your 16-char App Password (hidden): ")
app_password = getpass.getpass ("cshf zjhm zzpd zine")
print("\n--- Compose Your Email ---")
# 2. Take email details from the user
receiver_email = input("To (Recipient Email): ")
subject = input("Subject: ")
body = input("Write your message: ")

# 3. Build the email message
msg = EmailMessage()
msg["Subject"] = subject
msg["From"] = sender_email
msg["To"] = receiver_email
msg.set_content(body)

# 4. Connect to Gmail and send
context = ssl.create_default_context()

try:
  print("\nConnecting to Gmail server...")
  with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
    server.login(sender_email, app_password)
    server.send_message(msg)
  print("Success! Your email has been sent.")
except Exception as e:
  print(f"\nFailed to send email. Error: {e}")
