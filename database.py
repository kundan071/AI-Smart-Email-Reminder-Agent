import sqlite3


def create_database():
    connection = sqlite3.connect("reminders.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reminders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sr_no INTEGER,
            name TEXT,
            email TEXT,
            phone TEXT,
            event_type TEXT,
            event_date TEXT,
            event_time TEXT,
            message TEXT,
            channel TEXT,
            status TEXT,
            sent_at TEXT
        )
    """)

    connection.commit()
    connection.close()
    print("Database and table created successfully!")


def insert_reminder(sr_no, name, email, phone, event_type, event_date, event_time, message, channel, status):
    connection = sqlite3.connect("reminders.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO reminders
        (sr_no, name, email, phone, event_type, event_date, event_time, message, channel, status)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (sr_no, name, email, phone, event_type, event_date, event_time, message, channel, status))

    connection.commit()
    connection.close()


def get_pending_reminders_by_datetime(current_date, current_time):
    connection = sqlite3.connect("reminders.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, name, email, phone, event_type, event_date, event_time, message, channel, status
        FROM reminders
        WHERE status = 'Pending'
        AND event_date = ?
        AND event_time = ?
    """, (current_date, current_time))

    reminders = cursor.fetchall()
    connection.close()
    return reminders


def update_status(reminder_id, status, sent_at=None):
    connection = sqlite3.connect("reminders.db")
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE reminders
        SET status = ?, sent_at = ?
        WHERE id = ?
    """, (status, sent_at, reminder_id))

    connection.commit()
    connection.close()


def reminder_exists(email, phone, event_date, event_time, message):
    connection = sqlite3.connect("reminders.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*) FROM reminders
        WHERE email = ?
        AND phone = ?
        AND event_date = ?
        AND event_time = ?
        AND message = ?
    """, (email, phone, event_date, event_time, message))

    count = cursor.fetchone()[0]
    connection.close()
    return count > 0


def get_reminder_counts():
    connection = sqlite3.connect("reminders.db")
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM reminders WHERE status = 'Pending'")
    pending_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM reminders WHERE status = 'Sent'")
    sent_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM reminders WHERE status = 'Failed'")
    failed_count = cursor.fetchone()[0]

    connection.close()
    return pending_count, sent_count, failed_count


def get_all_reminders():
    connection = sqlite3.connect("reminders.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT sr_no, name, email, phone, event_type, event_date, event_time, message, channel, status, sent_at
        FROM reminders
    """)

    reminders = cursor.fetchall()
    connection.close()
    return reminders