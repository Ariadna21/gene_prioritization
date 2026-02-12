import streamlit as st
import pandas as pd
import sqlite3

st.title("Gene Tool Debug")

#db_file = "C:\\Users\\Ariadna\\source\\repos\\webGenPrior\\webGenPrior\\mainDB.db"
db_file = "mainDB.db"

st.write("Loading database...")

try:
    conn = sqlite3.connect(db_file)

    mterm_df = pd.read_sql_query("SELECT * FROM mterm", conn)
    dterm_df = pd.read_sql_query("SELECT * FROM dterm", conn)

    conn.close()

    st.write("Database loaded successfully")
    st.write("mterm rows:", len(mterm_df))
    st.write("dterm rows:", len(dterm_df))

except Exception as e:
    st.error(f"Database error: {e}")
    st.stop()

# show first rows
st.write("mterm preview")
st.dataframe(mterm_df.head())

# phenotype selector
if len(mterm_df) > 0:
    phenotypes = mterm_df['mterm'].unique()
    selected_phenotype = st.selectbox("Choose phenotype", phenotypes)
    st.write("Selected:", selected_phenotype)
else:
    st.error("mterm table is empty")

