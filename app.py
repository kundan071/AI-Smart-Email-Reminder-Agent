import streamlit as st
import pandas as pd

from database import create_database, get_reminder_counts, get_all_reminders


create_database()

st.set_page_config(
    page_title="AI Smart Email & WhatsApp Reminder Agent",
    page_icon="📧",
    layout="wide"
)

st.title("📧 AI Smart Email & WhatsApp Reminder Agent")

st.markdown("---")

pending_count, sent_count, failed_count = get_reminder_counts()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Pending", pending_count)
col2.metric("Sent", sent_count)
col3.metric("Failed", failed_count)
col4.metric("AI Status", "Active")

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

st.subheader("📊 Actual Reminder Status From Database")

records = get_all_reminders()

if records:
    db_data = pd.DataFrame(
        records,
        columns=[
            "Sr No",
            "Name",
            "Email",
            "Phone",
            "Event Type",
            "Date",
            "Time",
            "Message",
            "Channel",
            "Status",
            "Sent At"
        ]
    )

    status_filter = st.selectbox(
        "Filter by Status",
        ["All", "Pending", "Sent", "Failed"]
    )

    if status_filter != "All":
        db_data = db_data[db_data["Status"] == status_filter]

    st.dataframe(db_data, use_container_width=True)

else:
    st.info("No records found in database. Please run main.py or send reminders from backend.")

st.markdown("---")

st.subheader("🤖 Features")

st.write("✅ AI-generated personalized reminder messages")
st.write("✅ Email reminders using Gmail SMTP")
st.write("✅ WhatsApp reminders using Meta Cloud API")
st.write("✅ Channel support: Email / WhatsApp / Both")
st.write("✅ SQLite database integration")
st.write("✅ Pending / Sent / Failed status tracking")
st.write("✅ Duplicate reminder prevention")

st.markdown("---")

st.info("To start automatic scheduler, run: python main.py")