import email
import re
from pypdf import PdfReader
from models import Resume

def extract_text_from_pdf(pdf_path: str) -> str:
    reader = PdfReader(pdf_path)
    
    text = ""
    
    for page in reader.pages:
        text += page.extract_text()

    return text

def parse_resume(text: str) -> Resume:
    email_match = re.search(r"\S+@\S+", text)
    phone_match = re.search(r"\+?\d[\d\s\-]{8,}", text)
    
    name = text.split("\n")[0]

    skills = []
    skill_keywords = ["Python", "JavaScript", "React", "Docker", "SQL"]

    for skill in skill_keywords:
        if skill.lower() in text.lower():
            skills.append(skill)

    return Resume(
        name=name,
        email=email_match.group(0) if email_match else "",
        phone=phone_match.group(0) if phone_match else "",
        skills=skills
    )