import streamlit as st
import pandas as pd
from datetime import datetime
from utils.data_loader import load_data

st.set_page_config(
    page_title="Hello",
    page_icon="👋",
)

# Load data
df = load_data()

# st.title("🎈 My new Streamlit app")
# st.write(
#     "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
# )

# Sidebar navigation
page = st.sidebar.selectbox(
    "Navigate",
    ["Directory", "Trainer Profile", "Onboarding", "Admin"]
)

# Page routing
if page == "Directory":
    from pages.directory import directory_page
    directory_page(df)

elif page == "Trainer Profile":
    st.text("This is Trainer Profile")
elif page == "Onboarding":
    st.text("This is Onboarding")
elif page == "Admin":
    st.text("This is Admin")