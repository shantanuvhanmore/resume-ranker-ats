import os
import docx2txt
from pdfminer.high_level import extract_text as extract_pdf_text

def extract_text_from_file(filepath):
    if filepath.endswith(".pdf"):
        return extract_pdf_text(filepath)
    elif filepath.endswith(".docx"):
        return docx2txt.process(filepath)
    else:
        return ""
