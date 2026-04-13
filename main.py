import os
import time
import schedule
import logging
import requests
from openai import OpenAI
from dotenv import load_dotenv

# 1. SETUP
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Logging setup
logging.basicConfig(filename='automator.log', level=logging.INFO, 
                    format='%(asctime)s - %(levelname)s - %(message)s')

# 2. FUNCTIONS (The "Tools")

def fetch_notes(filename):
    """Reads the raw text from your log file."""
    with open(filename, "r") as file:
        return file.read()

def summarize_notes(content):
    """Sends notes to OpenAI for a summary."""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Summarize these daily notes into tasks."},
            {"role": "user", "content": content}
        ]
    )
    return response.choices[0].message.content

def save_summary(summary_text):
    """Saves the AI result to a new file with today's date."""
    date_str = time.strftime("%Y-%m-%d")
    filename = f"summary_{date_str}.md"
    with open(filename, "w") as file:
        file.write(f"# Daily Summary: {date_str}\n\n")
        file.write(summary_text)
    print(f"Summary saved to {filename}")

def run_automation():
    """The main task that runs on the schedule."""
    if not os.path.exists("daily_log.txt") or os.path.getsize("daily_log.txt") == 0:
        print("Log file is missing or empty. Skipping summary.")
        return
    
    print(f"Running automation at {time.strftime('%H:%M:%S')}...")
    try:
        raw_data = fetch_notes("daily_log.txt")
        if not raw_data.strip():
            logging.warning("Daily log was empty. Skipping.")
            return

        summary = summarize_notes(raw_data)
        save_summary(summary)
        logging.info("Automation completed successfully.")
        
        summary = summarize_notes(raw_data)
        save_summary(summary) # Still save it locally as a backup
        
        # NEW: Send to Discord
        send_to_discord(summary)
    
    except Exception as e:
        logging.error(f"Automation failed: {e}")
        print(f"An error occurred: {e}")



def send_to_discord(summary_text):
    # Get the URL from your .env file for security
    webhook_url = os.getenv("DISCORD_WEBHOOK_URL")
    
    # Discord formatting: we use a JSON payload
    payload = {
        "content": f"🚀 **Daily Summary Generated!**\n\n{summary_text}"
    }
    
    try:
        response = requests.post(webhook_url, json=payload)
        # 204 is the success code for Discord webhooks
        if response.status_code == 204:
            print("Summary successfully sent to Discord!")
        else:
            print(f"Failed to send to Discord. Status: {response.status_code}")
    except Exception as e:
        print(f"Webhook error: {e}")



# 3. THE EXECUTION BLOCK (The "Safety Switch")
if __name__ == "__main__":
    run_automation() # This will run it once immediately when you start the script
    # SET THE SCHEDULE (e.g., 6:00 PM)
    schedule.every().day.at("18:00").do(run_automation)

    print("Automator initialized. Waiting for scheduled time (18:00)...")
    print("Press Ctrl+C to stop the script.")

    # THE INFINITE LOOP
    while True:
        schedule.run_pending()
        time.sleep(60)