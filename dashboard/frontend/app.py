import streamlit as st



pages = {
    "Dashboard": [
        st.Page("dashboard/frontend/pages/dashboard.py", title="Dashboard"),
        st.Page("dashboard/frontend/pages/view_all_database.py", title="View All Events"),
    ],
}



pg = st.navigation(pages)
pg.run()





