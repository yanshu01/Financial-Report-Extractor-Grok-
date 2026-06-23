import streamlit as st
from parser import extract_pdf_text
from extractor import extract_financial_data
import os

st.set_page_config(page_title="Financial Report Extractor")

st.title("📊 Financial Report Extractor")
st.caption("Only 1-10 page PDF files will give the best results.")

uploaded_file = st.file_uploader(
    "Upload Financial Report PDF",
    type=["pdf"]
)

if uploaded_file:

    os.makedirs("uploads", exist_ok=True)

    file_path = os.path.join(
        "uploads",
        uploaded_file.name
    )

    with open(file_path, "wb") as f:
        f.write(uploaded_file.read())

    st.success("PDF Uploaded Successfully")

    with st.spinner("Extracting text from PDF..."):
        pdf_text = extract_pdf_text(file_path)

    with st.spinner("Analyzing report with Grok..."):
        result = extract_financial_data(pdf_text)

    st.subheader("Extracted Financial Data")
    st.json(result)

    with st.expander("View Extracted Text"):
        st.text(pdf_text[:5000])