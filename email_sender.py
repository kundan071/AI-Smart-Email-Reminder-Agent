import smtplib
from email.mime.text import MIMEText

def send_email(receiver_email, subject, body):

    sender_email = "kundanpatil071@gmail.com"

    app_password = "cdeuzpngnfnrkgle"

    message = MIMEText(body)

    message["Subject"] = subject
    message["From"] = sender_email
    message["To"] = receiver_email

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)

        server.starttls()

        server.login(sender_email, app_password)

        server.sendmail(
            sender_email,
            receiver_email,
            message.as_string()
        )

        server.quit()

        print(f"Email sent successfully to {receiver_email}")

    except Exception as e:
        print("Error sending email:")
        print(e)