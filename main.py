from ai_generator import generate_email_message
import pandas as pd
from datetime import datetime
import schedule
import time

from whatsapp_sender import send_whatsapp_message

from database import (
    create_database,
    insert_reminder,
    get_pending_reminders_by_datetime,
    update_status,
    reminder_exists
)

from email_sender import send_email


def import_excel_to_database():
    file_path = "reminders.xlsx"

    create_database()
    data = pd.read_excel(file_path)

    for index, row in data.iterrows():

        event_date = pd.to_datetime(row["event_date"]).strftime("%d-%m-%Y")
        event_time = pd.to_datetime(str(row["event_time"])).strftime("%I:%M %p")

        phone = str(row["phone"]).replace("+", "").replace(" ", "").strip()
        channel = str(row["channel"]).lower().strip()

        if not reminder_exists(
            row["email"],
            phone,
            event_date,
            event_time,
            row["message"]
        ):
            insert_reminder(
                int(row["sr no"]),
                row["name"],
                row["email"],
                phone,
                row["event_type"],
                event_date,
                event_time,
                row["message"],
                channel,
                row["status"]
            )

            print(f"New reminder inserted for {row['name']}")

        else:
            print(f"Reminder already exists for {row['name']}, skipping...")

    print("Excel data inserted into database successfully!")


def send_pending_reminders():

    current_date = datetime.now().strftime("%d-%m-%Y")
    current_time = datetime.now().strftime("%I:%M %p")

    print("-----------------------------")
    print("Checking reminders...")
    print("Current date:", current_date)
    print("Current time:", current_time)

    reminders = get_pending_reminders_by_datetime(current_date, current_time)

    if len(reminders) == 0:
        print("No pending reminders found.")
        return

    for reminder in reminders:

        reminder_id = reminder[0]
        name = reminder[1]
        email = reminder[2]
        phone = reminder[3]
        event_type = reminder[4]
        message = reminder[7]
        channel = str(reminder[8]).lower().strip()

        subject = f"{event_type} Reminder"

        try:
            ai_message = generate_email_message(name, event_type, message)
        except Exception as e:
            print("AI message generation failed. Using fallback message.")
            print(e)
            ai_message = f"This is a reminder for your {event_type}. {message}"

        email_body = f"""
Hello {name},

{ai_message}

Regards,
AI Smart Email Reminder Agent
"""

        whatsapp_message = f"""
Hello {name},

{ai_message}

- AI Smart Email Reminder Agent
"""

        email_success = False
        whatsapp_success = False

        if channel in ["email", "both"]:
            email_success = send_email(email, subject, email_body)

        if channel in ["whatsapp", "both"]:
            whatsapp_success = send_whatsapp_message(phone, whatsapp_message)

        if channel == "email" and email_success:
            final_status = "Sent"
        elif channel == "whatsapp" and whatsapp_success:
            final_status = "Sent"
        elif channel == "both" and email_success and whatsapp_success:
            final_status = "Sent"
        else:
            final_status = "Failed"

        sent_at = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

        update_status(reminder_id, final_status, sent_at)

        print(f"Status updated to {final_status} for {name}")


def start_agent():

    import_excel_to_database()

    print("Agent started successfully.")
    print("It will check reminders every 10 seconds.")
    print("Keep this terminal open.")

    send_pending_reminders()

    schedule.every(10).seconds.do(send_pending_reminders)

    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    start_agent()