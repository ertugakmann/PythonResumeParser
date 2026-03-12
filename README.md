# Python Resume Parser

A simple Python project that extracts structured information from PDF resumes and exports the data as JSON.

This project demonstrates how to build a small document processing pipeline using Python, including PDF text extraction, pattern matching with regular expressions, and structured data modeling.

## Features

- Extract text from PDF resumes
- Detect email addresses using regex
- Detect phone numbers using regex
- Identify basic technical skills from the document
- Convert extracted data into structured JSON output
- Use Pydantic models for data validation

## Project Structure

```
resume-parser
│
├ app.py
├ parser.py
├ models.py
├ sample_resume.pdf
├ output.json
└ requirements.txt
```

### app.py

Entry point of the application.
Reads the PDF file, parses the resume data, and saves the structured output as JSON.

### parser.py

Contains the logic for:

- extracting text from the PDF
- parsing the resume content
- detecting email, phone, and skills

### models.py

Defines the structured data model using Pydantic.

## Installation

Clone the repository and create a virtual environment.

```
git clone <your-repo-url>
cd resume-parser
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```
pip install -r requirements.txt
```

## Usage

Place a resume PDF in the project directory and run:

```
python app.py
```

The script will:

1. Read the resume PDF
2. Extract text from the document
3. Parse key information
4. Save the result to `output.json`

Example output:

```
{
    "name": "John Doe",
    "email": "john.doe@email.com",
    "phone": "+44 7123 456 789",
    "skills": [
        "Python",
        "JavaScript",
        "React",
        "Docker",
        "SQL"
    ]
}
```

## Technologies Used

- Python
- PyPDF
- Pydantic
- Regular Expressions

## Limitations

This project uses simple rule-based extraction. Resume formats vary widely, so the parser may not work for all documents.

More advanced solutions typically use:

- NLP techniques
- Named Entity Recognition
- Large Language Models

## Learning Goals

This project was built to practice:

- Python file processing
- PDF text extraction
- Regex-based information extraction
- Data modeling with Pydantic
- Building small data pipelines
