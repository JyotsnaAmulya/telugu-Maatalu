# app.py
import streamlit as st
from db_functions import store_entry, get_entry

st.title("తెలుగు మాటలు")
st.write("Upload text, audio, and images for Indian language, history, and culture.")

# Input fields
user_name = st.text_input("User Name")
language = st.text_input("Language")
category = st.selectbox("Category", ["Proverb", "Story", "Song","Idioms"])
text_data = st.text_area("Enter text")

audio_file = st.file_uploader("Upload audio", type=["wav", "mp3"])
image_file = st.file_uploader("Upload image", type=["png", "jpg", "jpeg"])

if st.button("Submit"):
    audio_bytes = audio_file.read() if audio_file else None
    image_bytes = image_file.read() if image_file else None

    entry_id = store_entry(user_name, language, category, text_data, audio_bytes, image_bytes)
    st.success(f"Data stored successfully with ID: {entry_id}")


