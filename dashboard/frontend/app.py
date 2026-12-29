import streamlit as st



pages = {
    "Dashboard": [
        st.Page("/Users/turjoybarua/Documents/project_EI3_B/dashboard/frontend/pages/home.py", title="Dashboard"),
        st.Page("/Users/turjoybarua/Documents/project_EI3_B/dashboard/frontend/pages/view_all_database.py", title="View All Events"),
    ],
}



pg = st.navigation(pages)
pg.run()





