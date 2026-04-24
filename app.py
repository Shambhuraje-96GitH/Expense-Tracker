import streamlit as st

from ai_insights import generate_insights
from analytics import analyze_expenses_df
from db import create_table
from expense import Expense
from finance_api import get_stock_data
from utils import add_expense, view_expenses


create_table()

st.set_page_config(page_title="Expense Tracker AI", layout="wide")
st.title("Smart Expense Tracker AI")

menu = st.sidebar.selectbox(
    "Menu",
    ["Add Expense", "View Expenses", "Analytics", "AI Insights", "Finance"],
)

if menu == "Add Expense":
    st.subheader("Add Expense")

    col1, col2 = st.columns(2)
    with col1:
        title = st.text_input("Title")
        amount = st.number_input("Amount", min_value=0.0, step=0.01)

    with col2:
        category = st.text_input("Category")
        date = st.date_input("Date")

    if st.button("Add Expense"):
        if not title.strip() or not category.strip():
            st.error("Title and category are required.")
        else:
            exp = Expense(title.strip(), amount, category.strip(), str(date))
            add_expense(exp)
            st.success("Expense added.")

elif menu == "View Expenses":
    st.subheader("All Expenses")
    data = view_expenses()
    st.dataframe(data, use_container_width=True)

elif menu == "Analytics":
    st.subheader("Analytics")
    df = analyze_expenses_df()

    if not df.empty:
        st.dataframe(df, use_container_width=True)
        category_summary = df.groupby("category", as_index=False)["amount"].sum()
        st.bar_chart(category_summary, x="category", y="amount")
    else:
        st.warning("No data available.")

elif menu == "AI Insights":
    st.subheader("AI Insights")

    df = analyze_expenses_df()

    if not df.empty:
        if st.button("Generate Insights"):
            with st.spinner("Thinking..."):
                insights = generate_insights(df)
                st.write(insights)
    else:
        st.warning("No data available.")

elif menu == "Finance":
    st.subheader("Stock Market")

    ticker = st.text_input("Enter stock symbol", placeholder="AAPL")
    if st.button("Fetch Data"):
        df = get_stock_data(ticker)

        if df is not None and not df.empty:
            st.line_chart(df["Close"])
            st.dataframe(df, use_container_width=True)
        else:
            st.error("Invalid ticker or no data returned.")
