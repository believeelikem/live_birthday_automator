# 🎂 Birthday Reminder Script (Python)

This simple Python script automatically sends an email reminder **one day before someone's birthday** using Gmail SMTP.  
It’s lightweight, cloud-friendly, and perfect for automation on [PythonAnywhere](https://www.pythonanywhere.com/).

---

## 🚀 Features

- ✅ Reads birthdays from a `birthday_dates.csv` file  
- 📅 Sends reminder emails a day before each birthday  

- 🧠 Automatically creates the CSV file if it doesn’t exist  
- 🔐 Works with Gmail’s **App Passwords** for secure login  
- ☁️ Can run automatically in the cloud (PythonAnywhere)

---

## 🗂️ Project Structure

birthday_reminder/
│
├── main.py # Main script
├── birthday_dates.csv # Stores names and birthdays (put your birthday data here in csv format)
├── log.txt # Logs activity (auto-created)
└── README.md # Project documentation

yaml
Copy code

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/live_birthday_automator.git
cd live_birthday_automator.git
2️⃣ Configure Gmail and Receivers
Open main.py and edit these lines with your own details:

python
Copy code
user_gmail = "your_gmail_here@gmail.com"
password = "your_app_password_here"
receivers = ["email1@example.com", "email2@example.com"]
⚠️ Important:
Do not use your normal Gmail password.
Use a Gmail App Password instead — create one here:
👉 https://myaccount.google.com/apppasswords

3️⃣ Run Locally
You can run the script manually to test it:

bash
Copy code
python main.py
When you run it:

It checks if tomorrow is someone’s birthday.

If yes, it sends a reminder email via Gmail.


☁️ Automate on PythonAnywhere
To make it run automatically every day:

Upload your files (main.py, birthday_dates.csv) to PythonAnywhere.

In your dashboard, go to Tasks → Add a Scheduled Task.

Set this command to run daily:

bash
Copy code
python3 /home/yourusername/main.py
Choose a time (e.g. 08:00) and click Create.

Done! Your reminder script will now run automatically every day. 🎉

🗓️ CSV File Format
The file birthday_dates.csv should look like this:

name	month	day
John	10	26
Jane	12	5

💡 The script will automatically create this file with sample data if it doesn’t already exist.


🛠️ Requirements
You only need Python 3.7+.
No extra installations are required because all libraries used are part of Python’s standard library:

csv

datetime

smtplib

os


Copy code
smtplib
csv
datetime
os
🧩 How It Works (Quick Summary)
The script checks today’s date.

It opens birthday_dates.csv and looks for birthdays that match tomorrow.

If a match is found:

It logs in to Gmail’s SMTP server using SSL.

It sends a reminder email to the list of receivers.

It writes the event into log.txt.

If no birthday is found, it logs “No upcoming birthdays found.”