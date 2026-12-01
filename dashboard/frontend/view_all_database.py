import streamlit as st
import pandas as pd
from numpy.random import default_rng as rng
from datetime import datetime




def run():



    page_element="""
    <style>
    .stApp {
    background-image: url("https://images.pexels.com/photos/8417258/pexels-photo-8417258.jpeg");
    background-size: cover;
    background-repeat: no-repeat;
    background-attachment: fixed;
    }
    .st-key-my_blur_box {filter: blur(4px);}
    </style>
    """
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
    date_col2.subheader(f":blue[{date}]", text_alignment="right",)

    #different pages
