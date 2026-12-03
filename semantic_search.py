import numpy as np
from embedding_model import generate_embeddings
from database import get_all_jobs

# Retrieve jobs from SQLite
print("Loading jobs from SQLite...")

jobs = get_all_jobs()

print("Loaded", len(jobs), "jobs from database!")


# Convert database job records into searchable text
job_descriptions = []

for job in jobs:

    description = (
        f"{job['title']} at {job['company']}. "
        f"Required skills: {', '.join(job['required_skills'])}"
    )

    job_descriptions.append(description)

# Generate embeddings for database jobs
print("\nGenerating job embeddings...")

job_embeddings = generate_embeddings(job_descriptions)

print("Job embeddings generated successfully!")

def search_similar_jobs(candidate_query, candidate_skills=None, top_k=3):

    if candidate_skills is None:
        candidate_skills = []

    # Generate embedding for candidate query
    query_embedding = generate_embeddings([candidate_query])

    # Calculate cosine similarity
    similarity_scores = np.dot(
        job_embeddings,
        query_embedding[0]
    )
    results = []
    # Compare candidate skills with job requirements
    for index, job in enumerate(jobs):
        required_skills = job["required_skills"]
        matched_skills = [
            skill for skill in required_skills
            if skill.lower() in [
                candidate_skill.lower()
                for candidate_skill in candidate_skills
            ]
        ]
        # Calculate skill matching percentage
        if required_skills:
            skill_match_score = (
                len(matched_skills) / len(required_skills)
            )
        else:
            skill_match_score = 0.0

        semantic_score = float(similarity_scores[index])

        # Combine both scores
        final_score = (
            0.7 * semantic_score
            + 0.3 * skill_match_score
        )

        results.append({
            "id": job["id"],
            "title": job["title"],
            "company": job["company"],
            "required_skills": required_skills,
            "matched_skills": matched_skills,
            "semantic_score": semantic_score,
            "skill_match_score": skill_match_score,
            "final_score": final_score
        })

    # Rank jobs by final score
    results.sort(
        key=lambda job: job["final_score"],
        reverse=True
    )

    return results[:top_k]


if __name__ == "__main__":

    print("\n===================================")
    print("    DATABASE-BASED JOB SEARCH")
    print("===================================")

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

    results = search_similar_jobs(
        candidate_query,
        candidate_skills,
        top_k=3
    )

    print("\nRanked Job Recommendations:")

    for result in results:

        print("\n-----------------------------------")
        print("Job ID:", result["id"])
        print("Job:", result["title"])
        print("Company:", result["company"])
        print("Required Skills:", result["required_skills"])
        print("Matched Skills:", result["matched_skills"])

        print(
            "Semantic Score:",
            round(result["semantic_score"], 4)
        )
        print(
            "Skill Match Score:",
            round(result["skill_match_score"], 4)
        )

        print(
            "Final Score:",
            round(result["final_score"], 4)
        )