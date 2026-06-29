import streamlit as st
from datetime import datetime
import utils
import pandas as pd

if not os.path.exists("expenses.csv"):
    df = pd.DataFrame(columns=["Date","Category","Amount","Description"])
    df.to_csv("expenses.csv", index=False)

st.set_page_config(page_title="Expense Tracker", layout="wide")

st.title("💰 Smart Expense Tracker")

# Sidebar
st.sidebar.header("➕ Add Expense")

category = st.sidebar.selectbox("Category", ["Food","Travel","Shopping","Other"])
amount = st.sidebar.number_input("Amount", min_value=0)
desc = st.sidebar.text_input("Description")

if st.sidebar.button("Add Expense"):
    date = datetime.now().strftime("%Y-%m-%d")
    utils.add_expense(date, category, amount, desc)
    st.sidebar.success("Added ✅")

# Load Data
df = utils.load_data()

# 📊 Metrics
st.subheader("📊 Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Expense", f"₹{df['Amount'].sum()}")
col2.metric("Average Expense", f"₹{df['Amount'].mean():.2f}" if not df.empty else "0")
col3.metric("Total Entries", len(df))

# 📈 Charts
st.subheader("📊 Analysis")

if not df.empty:
    col1, col2 = st.columns(2)

    # Category chart
    with col1:
        st.write("### Category-wise Expense")
        st.bar_chart(df.groupby("Category")["Amount"].sum())

    # Trend chart
    with col2:
        st.write("### Expense Trend")
        df["Date"] = pd.to_datetime(df["Date"])
        df = df.sort_values("Date")
        st.line_chart(df.set_index("Date")["Amount"])

# 📋 Table
st.subheader("📋 All Expenses")
st.dataframe(df)