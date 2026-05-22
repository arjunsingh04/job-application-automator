# send_mail.py

import smtplib
import os
import time
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication


# =============================
# 🔧 CONFIG —
# =============================

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

SENDER_EMAIL = "arjunics027@gmail.com"
SENDER_PASSWORD = "Your google app key" # Need to add google app key

EMAIL_SUBJECT = "Application for 4 years of QA Engineer (Manual + Automation)"

EMAIL_BODY = """Dear Hiring Team,
I hope you are doing well. I am writing to express my interest in a suitable opportunity as a Manual and Automation Test Engineer within your organization. With 4 years of experience in software testing and being ISTQB Certified, I bring strong expertise in functional testing, automation frameworks, and AI-assisted testing approaches. I leverage modern automation tools and AI-powered solutions to improve test efficiency, enhance coverage, and support faster, high-quality software delivery.

Please find my professional details below for your reference:
-Total Experience: 4 years
-Current CTC: 9.5 LPA
-Expected CTC: Decent hike over current salary
-Notice Period: 60 (Negotiable)
-Work Preference: Ready to work from office
-Current Location: New Delhi
-Certification: ISTQB Certified Tester

Kindly find my attached resume for your review. I would appreciate the opportunity to discuss any available openings that align with my profile.

Thanks and Regards,
Ujjwal Kumar

QA - Automation Engineer | ISTQB Certified
Contact No.: +91-7667202700
LinkedIn: https://www.linkedin.com/in/ujjwal-thakur247/
"""


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESUME_PATH = os.path.join(BASE_DIR, "apply", "ujjwal_4.1@2026.pdf")


# Blocked emails & domains
BLOCKED_EMAILS = {
    "info@jobcurator.in",

}

BLOCKED_DOMAINS = {

    "yahoo.com"
}


def should_send(email: str) -> bool:
    email = email.lower().strip()

    # exact block
    if email in BLOCKED_EMAILS:
        return False

    # domain block
    domain = email.split("@")[-1]
    if domain in BLOCKED_DOMAINS:
        return False

    return True


def send_email(receiver_email: str) -> bool:
    """Send job application email with resume"""

    try:
        msg = MIMEMultipart()
        msg["Subject"] = EMAIL_SUBJECT
        msg["From"] = SENDER_EMAIL
        msg["To"] = receiver_email

        msg.attach(MIMEText(EMAIL_BODY, "plain"))

        if RESUME_PATH and os.path.exists(RESUME_PATH):
            with open(RESUME_PATH, "rb") as f:
                part = MIMEApplication(
                    f.read(),
                    Name=os.path.basename(RESUME_PATH)
                )
                part["Content-Disposition"] = (
                    f'attachment; filename="{os.path.basename(RESUME_PATH)}"'
                )
                msg.attach(part)
        else:
            print("⚠️ Resume not found, sending without attachment")

        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)

        server.send_message(msg)
        server.quit()

        print(f"✅ Sent to: {receiver_email}")
        return True

    except Exception as e:
        print(f"❌ Failed for {receiver_email}: {e}")
        return False


# 🚀 MAIN FLOW
if __name__ == "__main__":

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    file_path = os.path.join(BASE_DIR, "extracted_emails.txt")

    with open(file_path, "r") as f:
        email_list = [line.strip() for line in f if line.strip()]

    print("📨 Email dispatch process initiated.....")
    print("Total emails:", len(email_list))

    sent = 0
    skipped = 0

    for email in sorted(email_list):

        if not should_send(email):
            print(f"⏭️ Skipped: {email}")
            skipped += 1
            continue

        if send_email(email):
            sent += 1

        time.sleep(3)

    print("\n✅ Email dispatch completed.")
    print(f"✔️ Sent: {sent}")
    print(f"⏭️ Skipped: {skipped}")
