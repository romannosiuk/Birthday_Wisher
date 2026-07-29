# Birthday Wisher 🎂

An automated birthday greeting application that sends personalized emails to your friends and family on their birthdays.

## Features

✨ **Automated Birthday Emails** - Automatically sends greeting emails on birthdays
🎲 **Random Templates** - Randomly selects from multiple birthday letter templates
📧 **Gmail Integration** - Uses Gmail's SMTP server to send emails
🔐 **Secure Credentials** - Stores sensitive data in environment variables
📊 **CSV-based Contact List** - Easy-to-manage birthdays from a CSV file

## Requirements

- Python 3.7+
- `pandas` - For reading CSV files
- `python-dotenv` - For environment variable management

## Installation

1. **Clone or download the project**

2. **Install dependencies**
   ```bash
   pip install pandas python-dotenv
   ```

3. **Configure Gmail credentials**
   - Create a `.env` file in the project root (see [Configuration](#configuration) section)
   - Alternatively, rename `.env.example` to `.env` and update the values

## Configuration

### Setting up Gmail App Password

1. Enable 2-Factor Authentication on your Google Account
2. Generate an [App Password](https://myaccount.google.com/apppasswords)
3. Create a `.env` file in the project root:

   ```env
   MY_EMAIL=your-email@gmail.com
   PASSWORD=your-16-character-app-password
   ```

⚠️ **Important:** Never commit `.env` to version control. It's already added to `.gitignore`.

## Project Structure

```
birthday-wisher/
├── main.py                 # Main application script
├── birthdays.csv           # CSV file with birthday data
├── letter_templates/       # Directory with birthday letter templates
│   ├── letter_1.txt
│   ├── letter_2.txt
│   └── letter_3.txt
├── .env                    # Environment variables (not in version control)
├── .gitignore              # Git ignore file
└── README.md               # This file
```

## Usage

### Running the Application

```bash
python main.py
```

The script will:
1. Check today's date
2. Look for any birthdays in `birthdays.csv` matching today
3. If found, randomly select a letter template
4. Replace `[NAME]` placeholder with the person's name
5. Send a personalized email via Gmail
6. Display a message indicating success or no birthdays today

### Adding Birthdays

Edit `birthdays.csv` and add entries in this format:

```csv
name,email,year,month,day
John Doe,john@example.com,1990,03,15
Jane Smith,jane@example.com,1995,07,22
```

**Columns:**
- `name` - Person's name
- `email` - Their email address
- `year` - Birth year (for future use)
- `month` - Birth month (1-12)
- `day` - Birth day (1-31)

### Customizing Letter Templates

Edit the files in `letter_templates/` folder:

```txt
Dear [NAME],

Happy birthday! Wishing you a wonderful day filled with joy and laughter!

Best wishes,
Your Friend
```

Use `[NAME]` placeholder - it will be replaced with the recipient's name.

## How It Works

```
┌─────────────────────────────────────────┐
│  1. Load credentials from .env file     │
│     (MY_EMAIL, PASSWORD)                │
└─────────────────────────────────────────┘
                   ↓
┌─────────────────────────────────────────┐
│  2. Read birthdays.csv                  │
└─────────────────────────────────────────┘
                   ↓
┌─────────────────────────────────────────┐
│  3. Check if today's date matches       │
│     any birthday in the list            │
└─────────────────────────────────────────┘
                   ↓
         ┌─── YES ────┬─── NO ───┐
         ↓            ↓
    ┌─────────┐   ┌──────────┐
    │ Send    │   │ Print    │
    │ Email   │   │ "No BD"  │
    └─────────┘   └──────────┘
```

## Automation

### macOS (Launchd)

To run the script automatically every day:

1. Create a plist file: `~/Library/LaunchAgents/com.birthday.wisher.plist`

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key>
  <string>com.birthday.wisher</string>
  <key>ProgramArguments</key>
  <array>
    <string>/usr/bin/python3</string>
    <string>/path/to/birthday-wisher/main.py</string>
  </array>
  <key>StartCalendarInterval</key>
  <dict>
    <key>Hour</key>
    <integer>9</integer>
    <key>Minute</key>
    <integer>0</integer>
  </dict>
</dict>
</plist>
```

2. Load the service:
   ```bash
   launchctl load ~/Library/LaunchAgents/com.birthday.wisher.plist
   ```

### Linux (Cron)

Add to crontab:

```bash
0 9 * * * /usr/bin/python3 /path/to/birthday-wisher/main.py
```

## Troubleshooting

### Email not sending?

1. **Check credentials**: Verify `MY_EMAIL` and `PASSWORD` in `.env`
2. **Gmail App Password**: Ensure you're using an [App Password](https://myaccount.google.com/apppasswords), not your regular password
3. **2FA enabled**: Gmail requires 2-Factor Authentication for App Passwords
4. **Connection issues**: Check your internet connection

### "birthdays.csv not found"

Ensure `birthdays.csv` exists in the project root directory with proper CSV format.

### "ValueError: MY_EMAIL и PASSWORD должны быть установлены"

Make sure `.env` file exists and contains both `MY_EMAIL` and `PASSWORD`.

## Security

- ✅ Credentials stored in `.env` file (not in code)
- ✅ `.env` file ignored by git (see `.gitignore`)
- ✅ Environment variables loaded at runtime
- ✅ No hardcoded sensitive information

## License

This project is open source and available for personal use.


---

