import pdfplumber
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

def create_document():
    doc = Document()

    # Open the PDF
    with pdfplumber.open("input.pdf") as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                # Add page text to Word doc
                p = doc.add_paragraph(text)
                p.paragraph_format.space_after = Pt(12)
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT

    # Save the Word file
    filename = "output.docx"
    doc.save(filename)
    return filename
