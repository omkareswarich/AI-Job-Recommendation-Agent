from resume_parser import extract_text_from_pdf
from skill_extractor import extract_skills
from rag_agent import get_job_recommendations


def recommend_jobs_from_resume(pdf_path):

    # Step 1: Extract text from the PDF
    print("\n[1] Reading PDF resume...")

    resume_text = extract_text_from_pdf(pdf_path)

    # Step 2: Extract candidate skills using AI
    print("\n[2] Extracting candidate skills...")

    candidate_skills = extract_skills(resume_text)

    print("\n========== CANDIDATE SKILLS ==========")

    for skill in candidate_skills:
        print("-", skill)

    # Step 3: Generate a candidate profile
    candidate_query = (
        "Find jobs suitable for a candidate with "
        + ", ".join(candidate_skills)
    )

    # Step 4: Search and recommend relevant jobs
    print("\n[3] Finding suitable jobs...")

    recommendations = get_job_recommendations(
        candidate_query,
        candidate_skills
    )

    return {
        "extracted_skills": candidate_skills,
        "recommendations": recommendations
    }

if __name__ == "__main__":

    pdf_path = input("Enter the PDF resume path: ")

    try:

        result = recommend_jobs_from_resume(pdf_path)

        print("\n====================================")
        print("       FINAL JOB RECOMMENDATIONS")
        print("====================================")

        print("\nExtracted Skills:")
        print(result["extracted_skills"])

        print("\nAI Recommendations:")
        print(result["recommendations"])

    except Exception as error:

        print("\nError:", error)