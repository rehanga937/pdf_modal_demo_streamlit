import streamlit as st
import base64
import fitz


PDF_FILEPATH = "ATPL Ground Training Series - Book 8 Human Performance and Limitations.pdf"

src = fitz.open(PDF_FILEPATH)
# crop for fast loading on the site
cropped = fitz.open()
cropped.insert_pdf(src, from_page=0, to_page=10)
pdf_bytes = cropped.tobytes()
b64_pdf = base64.b64encode(pdf_bytes).decode("utf-8")

@st.dialog("PDF Viewer")
def show_pdf_dialog(base64_pdf: str, page=1):

    pdf_html = f"""
        <iframe
            src="data:application/pdf;base64,{base64_pdf}#page={page}"
            width="100%"
            height="500"
            style="border:none;"
        ></iframe>
    """

    st.markdown(pdf_html, unsafe_allow_html=True)


# ---- Trigger ----
if st.button("Open PDF at page 5"):
    show_pdf_dialog(b64_pdf, page=5)
