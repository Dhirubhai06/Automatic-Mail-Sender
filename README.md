# Automatic-Mail-Sender
A Python-based automatic mail sender with support for bulk emails, attachments, and customizable email templates
# 📧 HR Mail Automation System

An automated Python-based application that sends personalized job application emails to HR recruiters using the Gmail API. The project securely authenticates with Google OAuth 2.0, retrieves recruiter information from Google Sheets, attaches resumes automatically, updates the sending status, and maintains detailed logs.

---

## ✨ Features

- 📨 Automatically send emails to HR recruiters
- 🔐 Secure Gmail authentication using Google OAuth 2.0
- 📄 Automatically attach your resume to every email
- 📊 Read recruiter details from Google Sheets
- ✅ Update email sending status in Google Sheets
- ⏰ Record sent date and time automatically
- 🚫 Skip recruiters who have already received emails
- 📝 Use customizable email templates
- 📂 Store logs for debugging and monitoring
- ⚡ Modular Python architecture
- 🔄 Easy to extend with new features

---

## 📁 Project Structure

```
HR-Mail-Automation/
│
├── attachments/             # Resume and supporting documents
│   └── Resume.pdf
│
├── credentials/             # Google API credentials
│   ├── credentials.json
│   └── token.json
│
├── data/                    # Configuration and local data
│
├── logs/                    # Application logs
│
├── modules/                 # Reusable utility modules
│
├── services/                # Gmail & Google Sheets services
│
├── templates/               # Email subject and body templates
│   ├── subject.txt
│   └── body.html
│
├── config.py                # Project configuration
├── main.py                  # Application entry point
├── requirements.txt         # Python dependencies
└── README.md
```

---

## ⚙️ Technologies Used

- Python 3.x
- Gmail API
- Google Sheets API
- Google OAuth 2.0
- Pandas
- gspread
- google-api-python-client
- google-auth
- google-auth-oauthlib

---

## 🔄 Workflow

1. Authenticate with Gmail using OAuth 2.0.
2. Load recruiter data from Google Sheets.
3. Read recruiter name, company, and email address.
4. Generate personalized email.
5. Attach resume automatically.
6. Send email through Gmail API.
7. Update Google Sheet with:
   - Status
   - Sent Date
   - Sent Time
8. Save activity logs.
9. Continue with the next recruiter.

---

## 📊 Google Sheet Example

| Name | Company | Email | Status | Sent Date | Sent Time |
|------|---------|-------|--------|-----------|-----------|
| John Doe | Google | john@gmail.com | Sent | 09-Jul-2026 | 10:30 PM |
| Jane Smith | Microsoft | jane@gmail.com | Pending | | |

---

## 🔑 Authentication

This project uses Google OAuth 2.0.

Required files:

```
credentials/
│── credentials.json
│── token.json
```

> **Note:** Never upload `credentials.json` or `token.json` to GitHub.

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/hr-mail-automation.git
```

Move into the project

```bash
cd hr-mail-automation
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run

```bash
python main.py
```

---

## 📂 Configuration

Update the following before running:

- Google Sheet ID
- Gmail OAuth Credentials
- Resume file path
- Email template
- Sender information

---

## 📌 Future Improvements

- AI-generated personalized emails
- Email scheduling
- Retry mechanism
- Dashboard
- Multiple Gmail accounts
- Email analytics
- Recruiter scraping
- PostgreSQL integration
- Docker deployment
- Web interface using Flask/FastAPI

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create your feature branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Added new feature"
```

4. Push to the branch

```bash
git push origin feature-name
```

5. Open a Pull Request

---

## 📜 License

This project is licensed under the MIT License.

---

## ⭐ Support

If this project helps you, consider giving it a ⭐ on GitHub.

Happy Coding! 🚀

If you find this project useful, please consider giving it a **⭐ Star** on GitHub. It helps others discover the project and motivates future development.
