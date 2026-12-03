import json
from resume_parser import extract_text_from_pdf
from tool_calling import client

SYSTEM_PROMPT = """
You extract skills from resumes.

Read the resume and identify technical and professional skills
that are explicitly mentioned or clearly demonstrated.

Do not invent skills.
Do not include personal information.
Remove duplicate skills.

Return only a JSON object in this exact format:
{"skills": ["Python", "Java", "SQL"]}

The skills value must always be a list of strings.
"""
def extract_skills(resume_text):

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": (
                    "Extract the skills from this resume:\n\n"
                    + resume_text
                )
            }
        ],
        response_format={"type": "json_object"},
        max_completion_tokens=2048
    )
    result = response.choices[0].message.content
    if not result:
        raise ValueError("The AI returned an empty response.")

    extracted_data = json.loads(result)

    skills = extracted_data.get("skills", [])

    if not isinstance(skills, list):
        raise ValueError("Invalid skills format returned by AI.")

    cleaned_skills = []

    for skill in skills:
        if isinstance(skill, str) and skill.strip():
            cleaned_skills.append(skill.strip())
    unique_skills = list(dict.fromkeys(cleaned_skills))
    return unique_skills
if __name__ == "__main__":
    pdf_path = input("Enter the PDF resume path: ")
    try:
        print("\n[1] Extracting resume text...")
        resume_text = extract_text_from_pdf(pdf_path)
        print("[2] Sending resume text to Groq AI...")
        skills = extract_skills(resume_text)
        print("\n========== EXTRACTED SKILLS ==========\n")
        for skill in skills:
            print("-", skill)
        print("\nTotal skills extracted:", len(skills))
    except Exception as error:
        print("\nError:", error)