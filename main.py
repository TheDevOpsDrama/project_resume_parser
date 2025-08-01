import re
import json
from utils.extract_text import extract_text_from_file

# 📧 Extract email
def extract_email(text):
    match = re.search(r'[\w\.-]+@[\w\.-]+', text)
    return match.group(0) if match else None

# 📞 Extract phone number
def extract_phone(text):
    match = re.search(r'(\+91[\-\s]?)?[0]?[6789]\d{9}', text)
    return match.group(0) if match else None

# 👤 Extract name (very basic: first line of resume)
def extract_name(text):
    lines = text.strip().split('\n')
    return lines[0] if lines else "Name not found"

# 🛠 Extract skills from predefined list
def extract_skills(text, skills_list):
    return [skill for skill in skills_list if skill.lower() in text.lower()]

# 🚀 App starts here
if _name_ == "_main_":
    resume_path = "resum/sample_resume.pdf"  # <-- Add your resume here
    raw_text = extract_text_from_file(resume_path)

    # You can expand this list
    skills_list = ["Python", "Java", "Docker", "AWS", "GCP", "Git", "Linux"]

    parsed_data = {
        "Name": extract_name(raw_text),
        "Email": extract_email(raw_text),
        "Phone": extract_phone(raw_text),
        "Skills": extract_skills(raw_text, skills_list)
    }

    # Save results to output file
    with open("output/parsed_resume.json", "w") as f:
        json.dump(parsed_data, f, indent=4)

    print("✅ Resume parsed! Check 'output/parsed_resume.json'")