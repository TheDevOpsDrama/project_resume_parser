from pdfminer.high_level import extract_text
from docx import document
import os

def extract_text_from_pdf(file_path):
    return extraxt_text(file_path)

def extract_text_from_docx(file_path):
    doc=document(file_path)
    return '\n'.join([para.text for para in doc.paragraphs])

def extract_text_from_file(file_path):
    ext=os.path,splitext(file_path)[1]
    if ext == '.pdf':
        return extract_text_from_pdf(file_path)
        elif ext == '.docx':
            return extract_text_from_docx(file_path)
            else:
                raise Exception("unsupported file format")