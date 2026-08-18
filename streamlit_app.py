import streamlit as st

st.set_page_config(
    page_title="Hello",
    page_icon="👋",
)
# st.title("🎈 My new Streamlit app")
# st.write(
#     "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
# )
page = st.sidebar.selectbox(
    "Navigate",
    ["Directory", "Trainer Profile", "Onboarding", "Admin"]
)
if page == "Directory":
    st.title("Trainer Directory")

elif page == "Trainer Profile":
    st.text("This is Trainer Profile")
elif page == "Onboarding":
    st.text("This is Onboarding")
elif page == "Admin":
    st.text("This is Admin")