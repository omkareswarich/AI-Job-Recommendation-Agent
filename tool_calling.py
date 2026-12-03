import os
import json

from dotenv import load_dotenv
from groq import Groq

# STEP 1: LOAD ENVIRONMENT VARIABLES

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY not found. Please check your .env file."
    )

# STEP 2: INITIALIZE GROQ CLIENT
client = Groq(
    api_key=api_key,
    timeout=30.0,
    max_retries=0
)

# STEP 3: SAMPLE JOB DATABASE
jobs = [
    {
        "id": 1,
        "title": "Python Developer",
        "company": "TechSoft",
        "required_skills": ["Python", "FastAPI", "SQL"]
    },
    {
        "id": 2,
        "title": "Java Developer",
        "company": "CodeWorks",
        "required_skills": ["Java", "Spring Boot", "SQL"]
    },
    {
        "id": 3,
        "title": "AI Engineer",
        "company": "AI Labs",
        "required_skills": ["Python", "LLMs", "FAISS"]
    },
    {
        "id": 4,
        "title": "Backend Developer",
        "company": "WebTech",
        "required_skills": ["Python", "FastAPI", "Docker"]
    },
    {
        "id": 5,
        "title": "Data Analyst",
        "company": "DataPro",
        "required_skills": ["Python", "SQL", "Power BI"]
    }
]

# STEP 4: PYTHON JOB SEARCH FUNCTION

def search_jobs(skills: list[str]):

    matched_jobs = []

    # Convert candidate skills to lowercase
    candidate_skills = [
        skill.lower() for skill in skills
    ]

    for job in jobs:

        matched_skills = []

        # Compare candidate skills with job skills
        for required_skill in job["required_skills"]:

            if required_skill.lower() in candidate_skills:
                matched_skills.append(required_skill)

        # Include jobs having at least one matching skill
        if matched_skills:

            matched_jobs.append({
                "id": job["id"],
                "title": job["title"],
                "company": job["company"],
                "matched_skills": matched_skills,
                "all_required_skills": job["required_skills"]
            })

    return matched_jobs

# STEP 5: DEFINE GROQ TOOL

tools = [
    {
        "type": "function",
        "function": {
            "name": "search_jobs",
            "description": (
                "Search the sample job database using "
                "the candidate's technical skills. "
                "Call this function when the candidate "
                "requests suitable job recommendations."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "skills": {
                        "type": "array",
                        "items": {
                            "type": "string"
                        },
                        "description": (
                            "Technical skills shared by the candidate."
                        )
                    }
                },
                "required": ["skills"]
            }
        }
    }
]

# STEP 6: STANDALONE TOOL-CALLING DEMO
# Runs ONLY when this file is executed directly

if __name__ == "__main__":

    print("Groq client initialized successfully!")

    user_message = (
        "Find jobs matching my technical skills: "
        "Python, Java and SQL."
    )

    # Send the request to Groq
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": user_message
            }
        ],
        tools=tools,
        tool_choice="auto",
        max_completion_tokens=512
    )

    message = response.choices[0].message

    print("\nLLM Response:")
    print(message)
    # Check whether Groq requested a tool call
    if message.tool_calls:
        conversation = [
            {
                "role": "user",
                "content": user_message
            },
            message.model_dump(exclude_none=True)
        ]
        # Execute the requested Python function
        for tool_call in message.tool_calls:
            function_name = tool_call.function.name
            arguments = json.loads(
                tool_call.function.arguments
            )
            if function_name == "search_jobs":
                tool_result = search_jobs(**arguments)
                print("\nPython Tool Executed!")
                print("\nRetrieved Jobs:")
                for job in tool_result:
                    print("\nJob:", job["title"])
                    print("Company:", job["company"])
                    print(
                        "Matched Skills:",
                        job["matched_skills"]
                    )
                # Send Python results back to Groq
                conversation.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(tool_result)
                })
        # Ask Groq to explain the retrieved results
        final_response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=conversation,
            max_completion_tokens=512
        )
        print("\nFinal Assistant Answer:")
        print(
            final_response.choices[0].message.content
        )
    else:
        print("\nNo tool call was requested.")
        print(message.content)