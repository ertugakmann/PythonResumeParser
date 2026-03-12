import json
from parser import extract_text_from_pdf, parse_resume

def main():

    pdf_file = "sample_resume.pdf"

    text= extract_text_from_pdf(pdf_file)
    resume_data = parse_resume(text)

    with open("output.json", "w") as file:
        json.dump(resume_data.model_dump(), file, indent=4)

    print("Resume parsed successfully and saved to output.json")

if __name__ == "__main__":
    main()