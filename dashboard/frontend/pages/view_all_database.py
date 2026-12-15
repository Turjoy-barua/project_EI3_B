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



DB_NAME = "somnia.db"
#import create_engine from sqlalchemy
from sqlalchemy import create_engine, inspect

#import pandas
import pandas as pd 


#read sql-murder-mystery.db datdabse using create_engine
engine = create_engine('sqlite:///somnia.db')

#connect to database eninge
db_connect = engine.connect()
#view tables in sql-murder-mystery database using table_names() method
inspector = inspect(engine)
db_tables = inspector.get_table_names()

#print table names in database
print(db_tables)


""" # Print results.
for row in df.itertuples():
    st.write(f"{row.name} has a :{row.pet}:")
 """


#different pages
