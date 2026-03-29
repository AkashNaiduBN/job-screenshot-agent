import smtplib
import os
from email.message import EmailMessage

def send_email(screenshots, failures):
    sender = os.getenv("EMAIL_USER")
    password = os.getenv("EMAIL_PASS")
    receiver = os.getenv("EMAIL_TO")

    msg = EmailMessage()
    msg["Subject"] = "Job Screenshot Report"
    msg["From"] = sender
    msg["To"] = receiver

    body = "Screenshots attached.\n\n"
    body += f"Success: {len(screenshots)}\n"
    body += f"Failed: {len(failures)}\n\n"

    if failures:
        body += "Failed URLs:\n"
        for url, err in failures:
            body += f"{url} -> {err}\n"

    msg.set_content(body)

    for file in screenshots:
        with open(file, "rb") as f:
            msg.add_attachment(
                f.read(),
                maintype="image",
                subtype="png",
                filename=os.path.basename(file)
            )

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(sender, password)
            smtp.send_message(msg)

        print("Email sent successfully!")

    except Exception as e:
        print(f"Email failed: {e}")