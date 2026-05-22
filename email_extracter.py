import imaplib
import email
import os
import re
import pdfplumber
from datetime import datetime

# =========================
# CONFIG
# =========================

EMAIL_ACCOUNT = "ujwllive247@gmail.com"
EMAIL_PASSWORD = "wtks qfrv olao kqav"
IMAP_SERVER = "imap.gmail.com"
SENDER_FILTER = "info@jobcurator.in"
PDF_FOLDER = "downloaded_pdfs"


EMAIL_REGEX = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

#Download and extract all the image....
def download_pdfs():

    print("Connecting to Gmail...")

    mail = imaplib.IMAP4_SSL(IMAP_SERVER)
    mail.login(EMAIL_ACCOUNT, EMAIL_PASSWORD)

    # open Job Curator label instead of inbox
    mail.select('"Job Curator"')

    # current date in IMAP format
    today = datetime.now().strftime("%d-%b-%Y")

    print("Searching emails for:", today)

    status, messages = mail.search(
        None,
        f'(FROM "{SENDER_FILTER}" ON "{today}")'
    )

    email_ids = messages[0].split()
    print("Emails found today:", len(email_ids))

    for email_id in email_ids:
        status, msg_data = mail.fetch(email_id, "(RFC822)")

        for response_part in msg_data:

            if isinstance(response_part, tuple):

                msg = email.message_from_bytes(response_part[1])

                for part in msg.walk():

                    if part.get_content_disposition() == "attachment":

                        filename = part.get_filename()

                        if filename and filename.endswith(".pdf"):

                            filepath = os.path.join(PDF_FOLDER, filename)

                            with open(filepath, "wb") as f:
                                f.write(part.get_payload(decode=True))

                            print("Downloaded:", filename)

    mail.logout()

# =========================
# STEP 2: EXTRACT EMAILS
# =========================

def extract_emails():

    all_emails = set()

    for file in os.listdir(PDF_FOLDER):

        if file.endswith(".pdf"):

            path = os.path.join(PDF_FOLDER, file)

            print("Parsing:", file)

            with pdfplumber.open(path) as pdf:

                for page in pdf.pages:

                    text = page.extract_text()

                    if text:

                        found = re.findall(EMAIL_REGEX, text)

                        all_emails.update(found)

    # save unique emails
    with open("extracted_emails.txt", "w") as f:
        for email_id in sorted(all_emails):
            f.write(email_id + "\n")

    print("Emails saved in extracted_emails.txt")

    return all_emails

# =========================
# MAIN
# =========================

def main():

    download_pdfs()

    emails = extract_emails()

    print("\nExtracted Emails:\n")

    for e in emails:
        print(e)

    print("\nTotal Emails Found:", len(emails))


if __name__ == "__main__":
    main()




