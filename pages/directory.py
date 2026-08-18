import streamlit as st

def directory_page(df):
    st.title("Trainer Directory")

    discipline = st.selectbox("Discipline", ["All"] + sorted(df["discipline"].unique()))
    region = st.selectbox("Region", ["All"] + sorted(df["region"].unique()))
    mode = st.selectbox("Mode", ["All"] + sorted(df["mode"].unique()))
    search = st.text_input("Search by name")

    filtered = df.copy()

    if discipline != "All":
        filtered = filtered[filtered["discipline"] == discipline]
    if region != "All":
        filtered = filtered[filtered["region"] == region]
    if mode != "All":
        filtered = filtered[filtered["mode"] == mode]
    if search:
        filtered = filtered[filtered["name"].str.contains(search, case=False)]

    st.dataframe(filtered)

