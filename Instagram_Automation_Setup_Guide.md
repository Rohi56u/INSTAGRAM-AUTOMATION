# Instagram Automation Setup Guide

This guide will help you set up your free Instagram automation system.

## 1. Prerequisites
- **Python 3.x** installed on your computer.
- An **Instagram Account** (Business or Creator account recommended).
- A **Gmail Account** (to send notification emails).
- A **Pexels API Key** (Free from [pexels.com/api](https://www.pexels.com/api/)).

## 2. Installation
1. Clone or download the automation scripts.
2. Install the required libraries:
   ```bash
   pip install moviepy instagrapi requests python-dotenv
   ```

## 3. Configuration
1. Rename `.env.example` to `.env`.
2. Open `.env` and fill in your details:
   - `INSTAGRAM_USERNAME`: Your Instagram handle.
   - `INSTAGRAM_PASSWORD`: Your Instagram password.
   - `EMAIL_USER`: Your Gmail address.
   - `EMAIL_PASSWORD`: Your Gmail **App Password** (not your regular password).
   - `PEXELS_API_KEY`: Your free API key from Pexels.

## 4. How to Run
To run the automation manually:
```bash
python main_automation.py
```

## 5. Scheduling (Daily at 11:00 AM)
### For Windows:
Use **Task Scheduler** to run `main_automation.py` every day at 11:00 AM.

### For Linux/Mac:
Add a cron job:
1. Open crontab: `crontab -e`
2. Add this line:
   ```bash
   0 11 * * * /usr/bin/python3 /path/to/your/main_automation.py
   ```

## 6. Important Notes
- **Security**: Never share your `.env` file with anyone.
- **Instagram Limits**: Don't post too frequently to avoid being flagged as spam. Once a day is safe.
- **Email**: If using Gmail, you MUST enable 2-Factor Authentication and create an "App Password" for the script to work.
