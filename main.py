from ai_generator import generate_email_message
import pandas as pd
from datetime import datetime
import schedule
import time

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

        event_date = pd.to_datetime(
            row["event_date"]
        ).strftime("%d-%m-%Y")

        event_time = pd.to_datetime(
            str(row["event_time"])
        ).strftime("%I:%M %p")

        if not reminder_exists(
            row["email"],
            event_date,
            event_time,
            row["message"]
        ):

            insert_reminder(
                int(row["sr no"]),
                row["name"],
                row["email"],
                row["event_type"],
                event_date,
                event_time,
                row["message"],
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

    reminders = get_pending_reminders_by_datetime(
        current_date,
        current_time
    )

    if len(reminders) == 0:
        print("No pending reminders found.")
        return

    for reminder in reminders:

        reminder_id = reminder[0]
        name = reminder[1]
        email = reminder[2]
        event_type = reminder[3]
        message = reminder[6]

        subject = f"{event_type} Reminder"

        ai_message = generate_email_message(
            name,
            event_type,
            message
        )

        body = f"""
Hello {name},

{ai_message}

Regards,
AI Smart Email Reminder Agent
"""

        send_email(email, subject, body)

        update_status(reminder_id, "Sent")

        print(f"Status updated to Sent for {name}")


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

