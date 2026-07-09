from services.gmail_service import gmail_auth
from modules.excel_reader import load_hr_data
from modules.email_builder import build_email
from modules.gmail_sender import send_email
from modules.status import update_status
from modules.logger import write_log
from config import *

import time
import random

print("=" * 60)
print("AI EMAIL AUTOMATION")
print("=" * 60)

print("Connecting Gmail...")
service = gmail_auth()
print("✅ Gmail Connected Successfully")

df = load_hr_data(EXCEL_FILE)

print(f"📄 Total Records : {len(df)}")

with open(EMAIL_TEMPLATE, "r", encoding="utf-8") as f:
    template = f.read()

# Test Mode
# Sirf pehli 5 rows ke liye:
# for index, row in df.head(5).iterrows():

# Production Mode
for index, row in df.iterrows():

    # Skip already sent emails
    status = str(row.get("Status", "")).strip().lower()

    if status in ["sent", "skipped"]:
        print(
            f"⏭️ Skipped : {row['prospect_company_name']} ({status.title()})")
        continue

    hr_name = str(row["prospect_full_name"]).strip()
    company = str(row["prospect_company_name"]).strip()
    to_email = str(row["contact_professions_email"]).strip()

    # Skip blank email
    if to_email == "" or to_email.lower() == "nan":

        print(f"⚠️ Missing Email : {company}")

        update_status(
            EXCEL_FILE,
            index,
            "Skipped"
        )

        write_log(
            f"Skipped -> {company} -> Email Missing"
        )

        continue

    email_html = build_email(
        template,
        hr_name,
        company
    )

    subject = f"Application for Data Analyst Fresher Opportunities at {company}"

    try:

        send_email(
            service=service,
            sender_email="me",
            to_email=to_email,
            subject=subject,
            html_body=email_html,
            attachment_path=RESUME_FILE
        )

        print(f"✅ Sent : {company}")

        update_status(
            EXCEL_FILE,
            index,
            "Sent"
        )

        write_log(
            f"Sent -> {company} -> {to_email}"
        )

    except Exception as e:

        print(f"❌ Failed : {company}")

        print(e)

        update_status(
            EXCEL_FILE,
            index,
            "Failed"
        )

        write_log(
            f"Failed -> {company} -> {to_email} -> {e}"
        )

    delay = random.randint(MIN_DELAY, MAX_DELAY)

    print(f"⏳ Waiting {delay} seconds...\n")

    time.sleep(delay)

print("=" * 60)
print("🎉 ALL EMAILS COMPLETED")
print("=" * 60)
