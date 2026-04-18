# app.py

import streamlit as st
import google.generativeai as genai
import os
import time

from dotenv import load_dotenv
from utils import load_vectorstore

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------
st.set_page_config(
    page_title="Customer Support Chatbot",
    page_icon="💬",
    layout="centered"
)

# ---------------------------------------------------
# LOAD ENV
# ---------------------------------------------------
load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# ---------------------------------------------------
# CACHE RESOURCES
# ---------------------------------------------------
@st.cache_resource
def load_resources():
    db = load_vectorstore()

    primary_model = genai.GenerativeModel("gemini-2.5-flash-lite")
    backup_model = genai.GenerativeModel("gemini-2.5-flash-tts")

    return db, primary_model, backup_model


db, primary_model, backup_model = load_resources()

# ---------------------------------------------------
# CSS
# ---------------------------------------------------
st.markdown("""
<style>
.result-box {
    padding:18px;
    border-radius:14px;
    background:#f8f9fa;
    border:1px solid #e5e5e5;
    margin-top:15px;
    line-height:1.7;
    font-weight:500;
}

.red-box {
    padding:18px;
    border-radius:14px;
    background:#fff5f5;
    border:1px solid #ffcccc;
    margin-top:15px;
    line-height:1.7;
    color:#b00020;
    font-weight:600;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# HEADER
# ---------------------------------------------------
st.title("💬 Customer Support Chatbot")
st.caption("Ask questions based on customer support knowledge base")

# ---------------------------------------------------
# INPUT
# ---------------------------------------------------
query = st.text_input("Enter your question")

# ---------------------------------------------------
# BUTTON
# ---------------------------------------------------
if st.button("Ask"):

    if query.strip() == "":
        st.warning("Please enter a question.")
        st.stop()

    start = time.time()

    with st.spinner("🔍 Searching knowledge base..."):

        docs = db.similarity_search(query, k=1)

        if not docs:
            st.error("I apologize, no relevant information regarding the question from my database.")
            st.stop()

        context = docs[0].page_content.strip()

        if len(context) < 20:
            st.error("I apologize, no relevant information regarding the question from my database.")
            st.stop()

        prompt = f"""
You are a customer support assistant.

Use ONLY the given context.

Return ONLY:

1. Resolution

2. Contact


Do not mention labels like Resolution: or Contact: in the answer. Just provide the answer in a conversational manner.
Do not mention Sub Category.
Do not mention Priority.

Context:
{context}

Question:
{query}
"""

        # ---------------------------------------------------
        # PRIMARY MODEL
        # ---------------------------------------------------
        try:
            response = primary_model.generate_content(prompt)
            answer = response.text

        # ---------------------------------------------------
        # BACKUP MODEL
        # ---------------------------------------------------
        except:
            try:
                response = backup_model.generate_content(prompt)
                answer = response.text
            except:
                answer = "I apologize, service is temporarily unavailable."

    end = time.time()
    response_time = round(end - start, 2)

    # ---------------------------------------------------
    # HIGH PRIORITY CHECK
    # ---------------------------------------------------
    high_priority = "Priority: High" in context or "Priority:High" in context

    if high_priority:
        st.markdown(
            '<div class="priority-box">HIGH PRIORITY</div>',
            unsafe_allow_html=True
        )

    # ---------------------------------------------------
    # OUTPUT
    # ---------------------------------------------------
    high_priority = "Priority: High" in context or "Priority:High" in context

    if high_priority:
        st.markdown(
            f'<div class="red-box">{answer}</div>',
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f'<div class="result-box">{answer}</div>',
            unsafe_allow_html=True
        )

    st.caption(f"⏱ Response Time: {response_time} sec")