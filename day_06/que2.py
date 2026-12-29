#Q2:Create a Streamlit application that allows users to upload a CSV file and view its schema. Use an LLM to convert user questions into SQL queries, execute them on the CSV data using pandasql, and explain the results in simple English.

import streamlit as st
import pandas as pd
import pandasql as ps
import requests
import os
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

# Groq API details
URL = "https://api.groq.com/openai/v1/chat/completions"

MODEL = "openai/gpt-oss-120b"

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}


# Function to communicate with Groq LLM

def ask_groq(prompt):

    data = {
        "model": "openai/gpt-oss-120b",

        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],

        "temperature": 0
    }

    response = requests.post(
        URL,
        headers=HEADERS,
        json=data,
        timeout=120
    )

    if response.status_code != 200:
        st.error(f"Status Code: {response.status_code}")
        st.error(f"Groq Response: {response.text}")
        response.raise_for_status()

    return response.json()["choices"][0]["message"]["content"]

# Streamlit page configuration
st.set_page_config(
    page_title="CSV AI SQL Assistant",
    page_icon="📊"
)

st.title("📊 CSV AI SQL Assistant")

st.write(
    "Upload a CSV file, ask questions in English "
    "and get answers using SQL."
)


# Step 1: Upload CSV file
file = st.file_uploader(
    "Upload your CSV file",
    type=["csv"]
)


if file is not None:

    # Read CSV using pandas
    df = pd.read_csv(file)

    st.success("CSV uploaded successfully!")

    # Step 2: Display CSV data
    st.subheader("1. CSV Data")

    st.dataframe(df)

    # Step 3: Display schema
    st.subheader("2. CSV Schema")

    schema = pd.DataFrame({
        "Column Name": df.columns,
        "Data Type": df.dtypes.astype(str)
    })

    st.dataframe(schema)

    st.write("Total Rows:", len(df))
    st.write("Total Columns:", len(df.columns))

    # Step 4: Ask user question
    st.subheader("3. Ask a Question")

    question = st.text_input(
        "Enter your question:",
        placeholder="Find employees with salary greater than 50000"
    )

    if st.button("Generate SQL and Execute"):

        if not question.strip():

            st.warning("Please enter a question.")

        elif not API_KEY:

            st.error("Groq API key not found in .env file.")

        else:

            try:

                # Step 5: Generate SQL using LLM
                st.subheader("4. Generated SQL Query")

                prompt = f"""
You are an expert SQL developer.

The user has uploaded a CSV file.
The pandas DataFrame name is df.

CSV Schema:
{df.dtypes.to_string()}

Column names:
{list(df.columns)}

Sample records:
{df.head(5).to_string(index=False)}

User Question:
{question}

Instructions:
1. Generate an SQLite-compatible SQL query.
2. Use df as the table name.
3. Use only the available column names.
4. Generate only SELECT queries.
5. Do not modify or delete data.
6. Return only the SQL query.
7. Do not include markdown or explanations.
"""

                sql_query = ask_groq(prompt).strip()

                # Remove markdown formatting if returned
                sql_query = sql_query.replace(
                    "```sql", ""
                ).replace("```", "").strip()

                st.code(sql_query, language="sql")

                # Step 6: Validate query
                normalized_sql = sql_query.lstrip().upper()

                if not normalized_sql.startswith("SELECT"):

                    st.error("Only SELECT queries are allowed.")

                elif ";" in sql_query.rstrip().rstrip(";"):

                    st.error("Multiple SQL statements are not allowed.")

                else:

                    # Execute SQL using pandasql
                    st.subheader("5. Query Result")

                    result = ps.sqldf(
                        sql_query,
                        {"df": df}
                    )

                    st.dataframe(result)

                    st.success("SQL executed successfully!")

                    # Step 7: Explain result using LLM
                    st.subheader("6. Result Explanation")

                    explain_prompt = f"""
You are a helpful data analyst.

User Question:
{question}

SQL Query:
{sql_query}

Query Result:
{result.head(30).to_string(index=False)}

Total result rows: {len(result)}

Explain the result in simple English.
Tell the user what the query found.
If there are no records, clearly mention that.
Do not invent information.
"""

                    explanation = ask_groq(explain_prompt)

                    st.write(explanation)

            except Exception as e:

                st.error(f"Error: {e}")

else:

    st.info("Please upload a CSV file to get started.")
