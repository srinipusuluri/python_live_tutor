r"""Python Zero-to-Practice | A3 AI projects | Lesson 24: 24. Resume Analyzer

Extract skills, education and experience from a resume PDF into structured
information.

Run:  python A3_24_resume_analyzer.py

Expected output:
    Example output:
    {
      "email": "ana@example.com",
      "years_experience": 5,
      "skills": ["python", "sql"],
      "education": ["B.Tech, Example University"],
      "organizations": ["Example Corp"]
    }
"""

# pip install pypdf spacy
# python -m spacy download en_core_web_sm
# re finds text patterns, spaCy understands language
import json
import re
import spacy
from pypdf import PdfReader

# The skills we are looking for
SKILLS = {"python", "sql", "salesforce", "aws", "docker", "pandas", "machine learning"}
# Load the small English language model
nlp = spacy.load("en_core_web_sm")

# Read all the text from the resume
reader = PdfReader("resume.pdf")
text = "\n".join(page.extract_text() or "" for page in reader.pages)
document = nlp(text)

# Regular expressions find the email, years of experience and education
email = re.search(r"[\w.]+@[\w.]+\.\w+", text)
years = re.search(r"(\d+)\+?\s*years", text, re.IGNORECASE)
education = [line.strip() for line in text.splitlines()
             if re.search(r"university|college|bachelor|master|b\.?tech|m\.?tech", line, re.IGNORECASE)]

# Put everything we found into one dictionary
result = {
    "email": email.group() if email else None,
    "years_experience": int(years.group(1)) if years else None,
    "skills": sorted(skill for skill in SKILLS if skill in text.lower()),
    "education": education[:3],
    "organizations": sorted({e.text for e in document.ents if e.label_ == "ORG"})[:5],
}
# Print it in an easy-to-read layout
print(json.dumps(result, indent=2))
