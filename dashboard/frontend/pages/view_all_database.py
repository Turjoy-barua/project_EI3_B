""" import streamlit as st
import pandas as pd
from numpy.random import default_rng as rng
from datetime import datetime
from datetime import datetime
import sqlite3

page_element='''
<style>
.stApp {
background-image: url("https://images.pexels.com/photos/8417258/pexels-photo-8417258.jpeg");
background-size: cover;
background-repeat: no-repeat;
background-attachment: fixed;
}
.st-key-my_blur_box {filter: blur(4px);}
</style>
'''
st.markdown(page_element, unsafe_allow_html=True)

st.set_page_config( # --> configuring the page
    page_title="weatherlive",
    page_icon="🌦️",
    layout="wide",
)
# top bar
top_col1, top_col2 = st.columns(2)
top_col1.header("Somnia dashboard")
date = datetime.now().strftime("%a %d %b %Y")


date_content = [date, ]
date_col1, date_col2 = top_col2.columns(2)
st.badge("Device online", width="stretch", color="green")
"""

# database connection (local)

import streamlit as st
import pandas as pd
import sqlite3
from pathlib import Path
DB_NAME = Path(__file__).resolve().parent.parent.parent.parent.joinpath("somnia.db")
st.title("Somnia Database Explorer")

conn = sqlite3.connect(DB_NAME)




tables = pd.read_sql_query(
    "SELECT name FROM sqlite_master WHERE type='table'",
    conn
)["name"].tolist()

if tables:
    selected_table = st.selectbox(
        "Select a database table",
        tables
    )

    # Read selected table
    df = pd.read_sql_query(
        f'SELECT * FROM "{selected_table}"',
        conn
    )

    st.subheader(f"Table: {selected_table}")

    # Display table
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.write(f"Total records: {len(df)}")

else:
    st.warning("No tables found in database.")

conn.close()