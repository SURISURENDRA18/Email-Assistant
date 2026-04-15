import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/generate-email"

st.title("Email Generation Assistant")

intent = st.text_input("Intent")
facts = st.text_area("Facts (one per line)")
tone = st.selectbox("Tone", ["professional", "formal", "polite", "urgent", "empathetic"])

if st.button("Generate Email"):
    facts_list = [f.strip() for f in facts.split("\n") if f.strip()]

    response = requests.post(API_URL, json={
        "intent": intent,
        "facts": facts_list,
        "tone": tone
    })

    if response.status_code == 200:
        st.subheader("Generated Email")
        st.write(response.json()["email"])
    else:
        st.error("Something went wrong")
        