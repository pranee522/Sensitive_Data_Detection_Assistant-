# 🔒 Sensitive Data Detection & Compliance Assistant

## 📌 Project Overview

Sensitive Data Detection & Compliance Assistant is an AI-powered application that detects sensitive information from uploaded documents, classifies the risk level, generates an AI-based compliance summary, and allows users to ask questions about the uploaded document.

The application supports PDF, TXT, and CSV files and is built using Streamlit and Google's Gemini AI.

---

## ✨ Features

- Upload PDF, TXT, and CSV documents
- Extract document text
- Detect sensitive information using Regular Expressions
- Identify:
  - Email Addresses
  - Phone Numbers
  - Aadhaar Numbers
  - PAN Numbers
  - Employee IDs
  - Bank Account Numbers
  - Credit Card Numbers
  - IFSC Codes
  - API Keys
  - Passwords
- Risk Classification
  - Low Risk
  - Medium Risk
  - High Risk
- AI-generated Compliance Summary
- Chat with the uploaded document using Gemini AI

---

## 🛠️ Technologies Used

- Python 3.10
- Streamlit
- Pandas
- pdfplumber
- Regular Expressions (Regex)
- Google Gemini AI
- python-dotenv

---

## 📁 Project Structure

```
Sensitive_Data_Detection_Assistant/
│
├── app.py
├── requirements.txt
├── .env
│
├── data/
│   ├── employee_records.csv
│   ├── confidential_report.txt
│   └── employee_security_report_final.pdf
│
└── utils/
    ├── file_reader.py
    ├── detector.py
    ├── risk_classifier.py
    ├── ai_summary.py
    └── chatbot.py
```

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Sensitive_Data_Detection_Assistant.git
```

Go to project folder

```bash
cd Sensitive_Data_Detection_Assistant
```

Create virtual environment

```bash
python -m venv venv
```

Activate virtual environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

---

## 📸 Sample Workflow

1. Upload a PDF, TXT, or CSV file.
2. View extracted text.
3. Detect sensitive information.
4. View risk classification.
5. Generate AI compliance summary.
6. Ask questions about the uploaded document.

---

## 📌 Future Improvements

- OCR support for scanned PDFs
- Automatic sensitive data masking
- Export compliance reports
- Multi-language document support

---

## 👩‍💻 Author

**Praneetha Goli**

LinkedIn:
https://linkedin.com/in/praneetha-goli

GitHub:
https://github.com/pranee522