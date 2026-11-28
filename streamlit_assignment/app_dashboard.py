import streamlit as st

st.title("Simple Sale Dashboard")
months = st.selectbox("Months", ["January", "February", "March", "April"])
sales = {"January": 1200, "February":1500,"March":900,"April":2000}

if months:
    st.metric(f"{months} month sales is ", sales[months])
    sales_detail = {"Month":sales.keys(),
                    "Sales": sales.values()}
    st.bar_chart(sales_detail, x="Month", y="Sales")