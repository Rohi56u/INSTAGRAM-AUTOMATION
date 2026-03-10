import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

load_dotenv()

def send_email(status, message):
    sender_email = os.getenv("EMAIL_USER")
    sender_password = os.getenv("EMAIL_PASSWORD")
    receiver_email = "rc8908969@gmail.com"
    
    if not sender_email or not sender_password:
        print("Error: Email credentials not found in .env file.")
        return

    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg['Subject'] = f"Instagram Automation Status: {status}"

    body = f"Hello,\n\nYour daily Instagram automation task has finished.\n\nStatus: {status}\nDetails: {message}\n\nBest regards,\nYour Automation Bot"
    msg.attach(MIMEText(body, 'plain'))

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, sender_password)
        text = msg.as_string()
        server.sendmail(sender_email, receiver_email, text)
        server.quit()
        print("Email sent successfully.")
    except Exception as e:
        print(f"Error sending email: {e}")

if __name__ == "__main__":
    send_email("Success", "The daily Reel has been uploaded successfully.")
