import streamlit as st
from pypdf import PdfReader

st.title("Resume Reader")
st.write("Upload your resume PDF to see a preview.")

uploaded_file = st.file_uploader("Upload your resume", type="pdf")

if uploaded_file is not None:
    reader = PdfReader(uploaded_file)

    full_text = ""
    for page in reader.pages:
        full_text += page.extract_text()

    st.subheader("First 500 characters:")
    st.write(full_text[:500])