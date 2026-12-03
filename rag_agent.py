import json

from semantic_search import search_similar_jobs
from tool_calling import client


SYSTEM_PROMPT = """
You are an AI Job Recommendation Assistant.

Your task is to explain why each retrieved job is relevant
to the candidate.

Rules:
1. Use only the retrieved job information.
2. Explain why each job is relevant to the candidate.
3. Do not invent job openings, companies, salaries, or requirements.
4. Respect the ranking order provided by Python.
5. Keep explanations short and beginner-friendly.
6. Return only valid JSON in this format:

{
    "explanations": [
        {
            "job_id": 1,
            "explanation": "A short explanation."
        }
    ]
}

Do not include Markdown formatting or code fences.
"""


def get_job_recommendations(candidate_query, candidate_skills):

    print("\n[1] Retrieving jobs from SQLite...")

    retrieved_jobs = search_similar_jobs(
        candidate_query,
        candidate_skills,
        top_k=3
    )

    print("[2] Retrieved", len(retrieved_jobs), "ranked jobs.")

    if not retrieved_jobs:
        return []

    # CALCULATE MATCHED AND MISSING SKILLS

    candidate_skills_lower = {
        skill.strip().lower()
        for skill in candidate_skills
    }

    structured_jobs = []

    for rank, job in enumerate(retrieved_jobs, start=1):

        required_skills = job["required_skills"]

        matched_skills = [
            skill
            for skill in required_skills
            if skill.lower() in candidate_skills_lower
        ]

        missing_skills = [
            skill
            for skill in required_skills
            if skill.lower() not in candidate_skills_lower
        ]

        structured_jobs.append({
            "rank": rank,
            "job_id": job["id"],
            "title": job["title"],
            "company": job["company"],
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "final_score": round(float(job["final_score"]), 4)
        })

    # PREPARE CONTEXT FOR THE LLM

    retrieved_context = []

    for job in structured_jobs:

        retrieved_context.append({
            "job_id": job["job_id"],
            "title": job["title"],
            "company": job["company"],
            "matched_skills": job["matched_skills"],
            "missing_skills": job["missing_skills"]
        })

    print("[3] Sending ranked job information to Groq...")

    # GENERATE JOB EXPLANATIONS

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
                    f"Candidate Query: {candidate_query}\n"
                    f"Candidate Skills: {candidate_skills}\n\n"
                    f"Retrieved Jobs:\n"
                    f"{json.dumps(retrieved_context, indent=2)}\n\n"
                    "Generate one short explanation for each job. "
                    "Use the exact job IDs provided. "
                    "Return the result in the requested JSON format."
                )
            }
        ],
        max_completion_tokens=1024
    )

    # PARSE LLM RESPONSE

    llm_content = response.choices[0].message.content

    explanations_by_job_id = {}

    try:

        llm_data = json.loads(llm_content)

        explanations = llm_data.get("explanations", [])

        for item in explanations:

            job_id = item.get("job_id")
            explanation = item.get("explanation")

            if isinstance(explanation, str) and explanation.strip():
                explanations_by_job_id[job_id] = explanation.strip()

    except (json.JSONDecodeError, AttributeError, TypeError):
        print("[Warning] Could not parse Groq explanations. Using fallback explanations.")

    # BUILD FINAL STRUCTURED RESPONSE

    recommendations = []

    for job in structured_jobs:

        job_id = job["job_id"]

        explanation = explanations_by_job_id.get(job_id)

        if not explanation:

            if not job["missing_skills"]:
                explanation = (
                    "The candidate has all the required skills for this job."
                )

            else:
                explanation = (
                    "The candidate matches some required skills. "
                    "Consider learning: "
                    + ", ".join(job["missing_skills"])
                    + "."
                )

        recommendations.append({
            **job,
            "explanation": explanation
        })

    print("[4] Structured recommendations generated.")

    return recommendations

# TEST THE RAG AGENT DIRECTLY

if __name__ == "__main__":

    print("====================================")
    print(" DATABASE-BASED RAG RECOMMENDATION")
    print("====================================")

    candidate_query = input(
        "\nWhat type of job are you looking for? "
    )

    skills_input = input(
        "\nEnter your skills separated by commas: "
    )

    candidate_skills = [
        skill.strip()
        for skill in skills_input.split(",")
        if skill.strip()
    ]

    result = get_job_recommendations(
        candidate_query,
        candidate_skills
    )

    print("\n====================================")
    print("       AI RECOMMENDATIONS      ")
    print("====================================")
    print(json.dumps(result, indent=4, ensure_ascii=False))