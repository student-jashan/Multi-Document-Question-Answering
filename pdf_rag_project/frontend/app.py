import streamlit as st
import requests

BACKEND_URL = "http://127.0.0.1:8000"

st.title("📄 PDF RAG Chatbot")

# Upload PDF

uploaded_file = st.file_uploader(
    "Upload a PDF",
    type=["pdf"]
)

if uploaded_file:

    files = {

        "file": (
            uploaded_file.name,

            uploaded_file,

            "application/pdf"
        )
    }

    response = requests.post(

        f"{BACKEND_URL}/upload",

        files=files

    )

    if response.status_code == 200:

        st.success(
            "PDF uploaded successfully"
        )

    else:

        st.error(
            "Upload failed"
        )

st.divider()

question = st.text_input(
    "Ask a question"
)

if st.button(
    "Ask"
):

    if question:

        response = requests.get(

            f"{BACKEND_URL}/ask",

            params={

                "question": question

            }

        )

        answer = response.json()

        st.subheader(
            "Answer"
        )

        st.write(
            answer["answer"]
        )