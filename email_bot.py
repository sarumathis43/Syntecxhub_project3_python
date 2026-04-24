import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


#email configuration
sender_email = ""
receiver_email = ""
password = ""

#create the email content
subject = "Test Email"
body = "Hello, this is a test email sent from python!"

message = MIMEMultipart()
message["From"] = sender_email
message["To"] = receiver_email
message["Subject"] = subject

message.attach(MIMEText(body, "plain"))

with smtplib.SMTP("smtp.gmail.com", 587)as server
    server.startls() #Upgrade the connection to a secure encrypted SSl/TLS connection
    server.login(sender_email, password) # log in to your email account
    server.send_message(message) # send the email

print("Email sent successfully")