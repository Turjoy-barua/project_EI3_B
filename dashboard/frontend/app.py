import streamlit as st



pages = {
    "Dashboard": [
        st.Page("pages/home.py", title="Dashboard"),
        st.Page("pages/homecopy_test.py", title="Dashboard TEST WORKING ?"), # a enlever
        st.Page("pages/ma_nuit.py", title="Ma Nuit"),
        st.Page("pages/view_all_database.py", title="View All Events"),
    ],
}



pg = st.navigation(pages)
pg.run()





