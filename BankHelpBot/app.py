import streamlit as st

# ---------- TITLE ----------
st.markdown("""
# 🏦 Welcome to *AI Banking Services*
### 💰 Banking & Finance Assistant
""")

# ---------- DISCLAIMER ----------
st.info("""
⚠️ **Disclaimer:**  
I am an AI-based assistant.  
I provide information and analysis only.  
Please do **not** consider my responses as official banking or financial advice.
""")

# ---------- SERVICE SELECTION ----------
service_type = st.radio(
    "Please choose a service:",
    ["🏦 Bank Services", "💰 Finance Services"]
)

# ---------- CHAT INPUT ----------
user_query = st.chat_input("Ask your question here...")

# ---------- BANK SERVICES ----------
if service_type == "🏦 Bank Services" and user_query:
    with st.chat_message("user"):
        st.write(user_query)

    q = user_query.lower()

    with st.chat_message("assistant"):
        if "kyc" in q:
            st.write("KYC requires Aadhaar, PAN, address proof, and photographs.")

        elif "open" in q and "account" in q:
            st.write("You can open Savings, Current, or RD account by submitting KYC documents.")

        elif "mini statement" in q or "10" in q:
            st.write("Mini statement shows last 10 transactions of your account.")

        elif "card" in q and "block" in q:
            st.write("Your card can be blocked instantly via mobile banking or by contacting bank support.")

        elif "payment" in q or "failed" in q:
            st.write("Payment failures may occur due to insufficient balance or network issues.")

        else:
            st.write("Please ask a bank-related query such as KYC, account, card, or transactions.")

# ---------- FINANCE SERVICES ----------
elif service_type == "💰 Finance Services" and user_query:
    with st.chat_message("user"):
        st.write(user_query)

    q = user_query.lower()

    with st.chat_message("assistant"):
        if "loan" in q:
            st.write("Loans include personal, education, home, and vehicle loans. Eligibility depends on income and credit score.")

        elif "fd" in q or "fixed deposit" in q:
            st.write("Fixed Deposits offer safe returns with interest rates based on tenure.")

        elif "interest" in q:
            st.write("Interest rates vary based on bank policy and market conditions.")

        elif "investment" in q:
            st.write("Investments should be planned based on risk, income, and financial goals.")

        else:
            st.write("Please ask finance-related questions like loans, FD, or investments.")
import mysql.connector
import streamlit as st

st.title("MySQL Connection Test")

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="YOUR_PASSWORD",
        database="bankdb"
    )
    st.success("✅ Connected to MySQL Database Successfully!")
    conn.close()

except Exception as e:
    st.error(f"❌ Connection Failed: {e}")
