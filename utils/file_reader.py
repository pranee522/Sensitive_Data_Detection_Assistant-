import pdfplumber
import pandas as pd

def read_pdf(file):
    text = ""

    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


def read_txt(file):
    return file.read().decode("utf-8")


def read_csv(file):
    df = pd.read_csv(file)
    return df.to_string(index=False)