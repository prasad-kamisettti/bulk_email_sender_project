import pandas as pd
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
import time
import random


# 1. Load recipient list from CSV
recipients = pd.read_csv("emails.csv")
recipients.columns = recipients.columns.str.strip().str.lower()
print("Columns detected:", recipients.columns.tolist())


# 2. Your SendGrid API Key
import os
API_KEY = os.getenv("SENDGRID_API_KEY")

# 3. Email subject
subject = "Paste your subject line here"

# 4. Email body template (triple quotes allow multi-line)
body_template = """Hi {name},

Hope you're having a great day.

Body message
"""

# 5. Initialize SendGrid client
sg = SendGridAPIClient(API_KEY)

# 6. Loop through recipients and send email
for index, row in recipients.iterrows():
    name = row["name"]
    email = row["email"]

    # Personalize message
    body = body_template.format(name=name)

    message = Mail(
        from_email="give your mail id from which you want to sent",  # Must match verified email in SendGrid
        to_emails=email,
        subject=subject,
        plain_text_content=body
    )

    try:
        response = sg.send(message)
        print(f"[SUCCESS] Email sent to {name} ({email}) | Status Code: {response.status_code}")
    except Exception as e:
        print(f"[FAILED] Could not send to {name} ({email}) | Error: {e}")

    # Wait
    time.sleep(random.randint(2, 5))

