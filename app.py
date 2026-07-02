import streamlit as st
from utils.file_reader import read_pdf, read_txt, read_csv
from utils.detector import detect_sensitive_data
from utils.risk_classifier import classify_risk
from utils.ai_summary import generate_summary
from utils.chatbot import ask_question

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Sensitive Data Detection & Compliance Assistant",
    page_icon="🔒",
    layout="wide"
)

# -------------------------------
# Title
# -------------------------------
st.title("🔒 Sensitive Data Detection & Compliance Assistant")

st.write("""
Upload a PDF, TXT, or CSV file to detect sensitive information,
classify risk level, generate a compliance summary, and ask questions about the document.
""")

# -------------------------------
# File Upload
# -------------------------------
uploaded_file = st.file_uploader(
    "📂 Upload your document",
    type=["pdf", "txt", "csv"]
)

# -------------------------------
# Read Uploaded File
# -------------------------------
if uploaded_file is not None:

    st.success(f"File Uploaded Successfully: {uploaded_file.name}")

    if uploaded_file.name.endswith(".pdf"):
        text = read_pdf(uploaded_file)

    elif uploaded_file.name.endswith(".txt"):
        text = read_txt(uploaded_file)

    elif uploaded_file.name.endswith(".csv"):
        text = read_csv(uploaded_file)

    else:
        text = ""

    # -------------------------------
    # Display Extracted Text
    # -------------------------------
    st.subheader("📄 Extracted Text")

    st.text_area(
        "Document Content",
        text,
        height=300
    )

    # -------------------------------
    # Sensitive Data Detection
    # -------------------------------
    st.subheader("🔍 Sensitive Data Detection")

    results = detect_sensitive_data(text)

    for category, values in results.items():

        st.write(f"### {category}")

        if values:
            for item in values:
                st.success(item)
        else:
            st.info("Not Found")

    # -------------------------------
    # Risk Classification
    # -------------------------------
    st.subheader("🚨 Risk Classification")

    risk = classify_risk(results)

    st.markdown(f"## {risk}")

    # -------------------------------
    # AI Compliance Summary
    # -------------------------------
    st.subheader("🤖 AI Compliance Summary")

    with st.spinner("Generating AI Summary..."):
        summary = generate_summary(text)

    st.markdown(summary)

# -------------------------------
# Chat with Document
# -------------------------------
st.subheader("💬 Chat with Document")

question = st.text_input("Ask a question about the uploaded document")

if st.button("Ask AI"):

    if question.strip() != "":

        with st.spinner("Thinking..."):

            answer = ask_question(text, question)

        st.success(answer)    