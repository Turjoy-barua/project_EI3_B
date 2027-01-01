import streamlit as st
import pandas as pd
from numpy.random import default_rng as rng
from datetime import datetime
import sqlite3
from pathlib import Path

DB_NAME = Path(__file__).resolve().parent.parent.parent.parent.joinpath("somnia.db")
#Pour la ligne du dessus en gros le fichier somnia db doit avoir un chemin fixe sinon ça fonctionne pas
#donc Path le crée et le 1er parent c'est le dossier dashboard et le 2e c'est le dossier projet
#resolve() c'est pour le chemin complet
def get_connection():
    # check_same_thread=False permet d'utiliser la connexion avec FastAPI et le thread des capteurs
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def recuperer_dernieres_mesures(limite: int = 10):
    with get_connection() as conn:
        lignes = conn.execute(
            """
            SELECT date_heure, temperature, humidite, lumiere, son
            FROM mesures_capteurs
            ORDER BY id DESC
            LIMIT ?
            """,
            (limite,),
        ).fetchall()
    # Remettre dans l'ordre chronologique (du plus ancien au plus récent) pour les graphiques
    return [dict(ligne) for ligne in reversed(lignes)]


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
    page_title="Somnia",
    page_icon="💤",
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

# side bar
home = st.Page("app.py", title="🏠Home", default=True)


# Navigation
#pg = st.navigation([home, page1, page2])









changes = list(rng(4).standard_normal(20))
print(changes)
data = [sum(changes[:i]) for i in range(20)]
delta = round(data[-1], 2)


col1, col2, col3, col4 = st.columns(4, gap="medium", border=True)






Mesures = recuperer_dernieres_mesures(20)

with col1:
    st.metric("Température", f"{recuperer_dernieres_mesures(20)[-1]["temperature"]}", f"{int(recuperer_dernieres_mesures(20)[-1]["temperature"])-int(recuperer_dernieres_mesures(20)[-2]["temperature"])}°C",
              chart_data=[1,2,3,2,1,5],
              chart_type="line", border=True)
with col2:
    st.metric("Humidité", f"{recuperer_dernieres_mesures(20)[-1]["humidite"]}%", f"{int(recuperer_dernieres_mesures(20)[-1]["humidite"])-int(recuperer_dernieres_mesures(20)[-2]["humidite"])}%",
              chart_data=[1,2,3,2,1,5],
              chart_type="line", border=True)

with col3:
    st.metric("Lumière", f"{recuperer_dernieres_mesures(20)[-1]["lumiere"]}lux", f"{int(recuperer_dernieres_mesures(20)[-1]["lumiere"])-int(recuperer_dernieres_mesures(20)[-2]["lumiere"])}lux",
              chart_data=[1,2,3,2,1,5],
              chart_type="line", border=True)

with col4:
    st.metric("Bruit", f"{recuperer_dernieres_mesures(20)[-1]["son"]}dB", f"{int(recuperer_dernieres_mesures(20)[-1]["son"])-int(recuperer_dernieres_mesures(20)[-2]["son"])}dB",
              chart_data=[1,2,3,2,1,5],
              chart_type="line", border=True)
    
    
    
col1, col2= st.columns([3,1], border=True)

def get_connection():
    # check_same_thread=False permet d'utiliser la connexion avec FastAPI et le thread des capteurs
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


with col1:
    st.header("Graph")
    df = pd.DataFrame({
    "Temp": [i["temperature"] for i in Mesures],
    "Hum": [i["humidite"] for i in Mesures],
    "Lum": [i["lumiere"] for i in Mesures],
    "sound": [i["son"] for i in Mesures],
})
    st.line_chart(df)
summary = [
    ("Environment condition", "Good"),
    ("Monitoring duration", "8H"),
    ("Average temperature", "25°C"),
    ("Average sound intensity", "19 units"),
    ("Average humidity", "20%")
]

#crée une fonction pour dire si le capteur marche bien ou pas

#crée 5 fonction pour summary 


Sensors_condition = [
    ("Temp & Hum", "Online"),
    ("Sound", "Off"),
    ("Light", "Online")
]
with col2:
    st.subheader("Tonight's activity")
    activity_container = st.container(border=True)
    with activity_container:
            for description, value in summary:
                summ_col1, summ_col2 = st.columns([3, 1])
                with summ_col1:
                            st.write(description)
                with summ_col2:
                            st.badge(value, color="orange")
    st.subheader("Sensors")
    sensor_container = st.container(border=True)
    with sensor_container:
        for description, value in Sensors_condition:
                summ_col1, summ_col2 = st.columns([3, 1])
                with summ_col1:
                            st.write(description)
                with summ_col2:
                    if value == "Online":
                            st.badge(value, color="green")
                    else:
                        st.badge(value, color="red")
        
        


recent_events = [
    ("23:15", "Light increase detected", "82 units"),
    ("22:30", "Noise peak detected", "76 units"),
    ("23:00", "Temperature increase", "+0.5 °C"),
    ("23:00", "Monitoring started", ""),
]

with st.container(border=True):

    col1, col2 = st.columns([3, 1])

    with col1:
        st.subheader("Recent Events")

    with col2:
        if st.button("View all ->"):
            st.switch_page("pages/view_all_database.py")
            
    st.divider()

    for time, description, value in recent_events:
        col1, col2 = st.columns([3, 1])
        with col1:
            st.write(description)

        with col2:
            st.caption(value)
            
        st.divider()