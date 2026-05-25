import streamlit as st
import pandas as pd
from main import import_excel_to_database, send_pending_reminders
from database import create_database, get_reminder_counts, get_all_reminders


create_database()


st.set_page_config(
    page_title="AI Smart Email Reminder Agent",
    page_icon="📧",
    layout="wide"
)

st.title("📧 AI Smart Email Reminder Agent")

st.markdown("---")

pending_count, sent_count = get_reminder_counts()

col1, col2, col3 = st.columns(3)

col1.metric("Pending Reminders", pending_count)
col2.metric("Emails Sent", sent_count)
col3.metric("AI Status", "Active")

st.markdown("---")

st.subheader("📂 Upload Reminder Excel File")

uploaded_file = st.file_uploader(
    "Choose Excel File",
    type=["xlsx"]
)

if uploaded_file is not None:
    data = pd.read_excel(uploaded_file)

    st.success("Excel file uploaded successfully!")

    st.subheader("📋 Uploaded Excel Preview Only")
    st.dataframe(data, use_container_width=True)

st.markdown("---")

st.subheader("📊 Database Reminder Status from Database")

records = get_all_reminders()

if records:
    db_data = pd.DataFrame(
        records,
        columns=[
            "Sr No",
            "Name",
            "Email",
            "Event Type",
            "Date",
            "Time",
            "Message",
            "Status"
        ]
    )

    st.dataframe(db_data, use_container_width=True)

else:
    st.info("No records found in database. Please run main.py to insert Excel data.")

st.markdown("---")

st.subheader("🤖 AI Features")

st.write("✅ AI-generated personalized emails")
st.write("✅ Automatic scheduler")
st.write("✅ Email status tracking")
st.write("✅ SQLite database integration")
st.write("✅ Duplicate reminder prevention")

st.markdown("---")



if st.button("📩 Send Due Reminders Now"):
    import_excel_to_database()
    send_pending_reminders()
    st.success("Due reminders checked and emails sent if matched.")
    st.rerun()