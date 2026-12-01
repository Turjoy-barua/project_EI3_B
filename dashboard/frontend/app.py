import streamlit as st



pages = {
    "Dashboard": [
        st.Page("pages/dashboard.py", title="Dashboard", default=True),
        st.Page("pages/view_all_database.py", title="View All Events"),
    ],
}



pg = st.navigation(pages)
pg.run()






