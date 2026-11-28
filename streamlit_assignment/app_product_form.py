import streamlit as st

list_of_products = [["Product","Category","Price"]]

st.sidebar.title("Enter Product")
name = st.sidebar.text_input("Product Name","Apple")
category = st.sidebar.selectbox("Choice Category!", ["Fruit", "Vegitable", "Electrics", "Vihicle"])
price = st.sidebar.number_input("Price", value=100)

if st.sidebar.button("Process"):
    st.success("Successfully Added.")
    list_of_products.append([name, category, price])
    st.table(list_of_products)
