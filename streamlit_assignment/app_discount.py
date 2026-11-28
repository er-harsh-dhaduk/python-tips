import streamlit as st

product_price = st.number_input("Add Product Price", value=1000)
discount = st.slider("Discount%", min_value=0, max_value=50, value=5)
if st.button("OK to calculate"):
    dis_amount = product_price * discount / 100
    st.success(f"Final Price is {product_price - dis_amount}")
    tabledata = [["Before", product_price], ["After",product_price - dis_amount ]]
    st.table(tabledata)
