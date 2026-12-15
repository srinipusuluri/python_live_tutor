r"""Python Zero-to-Practice | A1 Python projects | Lesson 06: 06. PDF Text Extractor

Extract text from PDF documents and save it into a TXT file, page by page.

Run:  python A1_06_pdf_text_extractor.py

Expected output:
    Example output:
    Extracted 3 pages to output.txt
"""

# pip install pypdf
# pypdf opens and reads PDF files
from pypdf import PdfReader

# Copy all the text in a PDF into a text file
def extract_text(pdf_path, txt_path="output.txt"):
    reader = PdfReader(pdf_path)
    # Collect the text of each page here
    pages = []
    # enumerate counts the pages, starting at 1
    for number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""            # empty string if a page has no text
        pages.append(f"--- Page {number} ---\n{text}")
    # Write everything to the file, one page after another
    with open(txt_path, "w", encoding="utf-8") as file:
        file.write("\n".join(pages))
    # Report how many pages were read
    return len(reader.pages)

count = extract_text("sample.pdf")                  # put a PDF named sample.pdf next to this script
print(f"Extracted {count} pages to output.txt")
