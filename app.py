import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Tampilan UI
st.set_page_config(page_title="Toko Bunga Indah Jaya", page_icon="🌸")
st.title("🌸 Chatbot Toko Bunga Indah Jaya")

# --- KONFIGURASI API KEY ---
# API key is loaded from .env file
# Make sure to create a .env file in the same directory with: GOOGLE_API_KEY=your_actual_api_key_here

# Inisialisasi Model (Parameter Kreatif: Temperature rendah agar fokus)
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.3)

# Simpan Riwayat Chat
if "messages" not in st.session_state:
    st.session_state.messages = []

# Tampilkan Chat Sebelumnya
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Input Chat
if prompt := st.chat_input("Halo! Ada yang bisa dibantu?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        # System Prompt (Kreativitas Use Case)
        system_prompt = "Kamu adalah asisten toko bunga 'Indah Jaya'. Jawablah dengan ramah dan tawarkan mawar atau melati."
        response = llm.invoke(f"{system_prompt} \n User: {prompt}")

        st.markdown(response.content)
        st.session_state.messages.append({"role": "assistant", "content": response.content})
        