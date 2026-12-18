import streamlit as st
import pandas as pd

st.title("CSV Data Explorer using SQL")
st.subheader("Upload your CSV file")

file = st.file_uploader("Upload any csv file")
if file:
    df=pd.read_csv(file)
    st.dataframe(df)

sql=st.chat_input("Enter sql query")
if sql:
    result = ps.sqldf(sql, {"data", df})
    st.dataframe(result)

