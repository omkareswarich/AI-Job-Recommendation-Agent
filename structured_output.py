import json
from json import JSONDecodeError
from pydantic import BaseModel, ValidationError
class WorkExperience(BaseModel):
    company: str
    job_title: str
    duration: str

class ResumeAnalysis(BaseModel):
    technical_skills: list[str]
    work_experience: list[WorkExperience]
mock_response = """
{
    "technical_skills": [
        "Python",
        "SQL",
        "FastAPI"
    ],
    "work_experience": [
        {
            "company": "TechNova",
            "job_title": "Python Developer",
            "duration": "6 months"
        }
    ]
}
"""
print(mock_response)
response_data = json.loads(mock_response)
analysis = ResumeAnalysis(**response_data)

print(analysis)
print(type(analysis))

print(type(response_data))
print(response_data)

print("Technical Skills:")

for skill in response_data["technical_skills"]:
    print(skill)

print("Work Experience:")

for experience in response_data["work_experience"]:
    print(experience["company"])
    print(experience["job_title"])
    print(experience["duration"])

invalid_response = {
    "technical_skills": "Python",
    "work_experience": []
}
try:
    invalid_analysis = ResumeAnalysis(**invalid_response)

    print(invalid_analysis)

except ValidationError as e:
    print("Invalid LLM response!")
    print(e)

invalid_json = """
{
    "technical_skills": ["Python", "SQL"],
    "work_experience": [
        "company": "TechNova"
    ]
}
"""
try:
    data = json.loads(invalid_json)
    print(data)
except JSONDecodeError as e:
    print("Invalid JSON response!")
    print(e)