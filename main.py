from fastapi import FastAPI, HTTPException
from resume_api import router as resume_router
from tool_calling import jobs
# CREATE FASTAPI APPLICATION
app = FastAPI(
    title="AI Job Recommendation Agent",
    description=(
        "An API that recommends jobs using semantic search, "
        "AI-powered resume analysis and an LLM."
    ),
    version="1.0.0"
)
# REGISTER RESUME API
app.include_router(resume_router)
# HOME PAGE
@app.get("/")
def home():
    return {
        "message": "Welcome to AI Job Recommendation Agent",
        "docs": "/docs",
        "resume_recommendation": "/recommend/resume"
    }

# HEALTH CHECK ENDPOINT
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "AI Job Recommendation API is running."
    }

# GET ALL JOBS OR FILTER BY COMPANY / SKILL
@app.get("/jobs")
def get_jobs(
    company: str | None = None,
    skill: str | None = None
):
    filtered_jobs = []
    for job in jobs:
        company_matches = (
            company is None
            or job["company"].lower() == company.lower()
        )
        skill_matches = (
            skill is None
            or skill.lower() in [
                job_skill.lower()
                for job_skill in job["required_skills"]
            ]
        )
        if company_matches and skill_matches:
            filtered_jobs.append(job)
    return filtered_jobs

# GET A JOB BY ID
@app.get("/jobs/{job_id}")
def get_job(job_id: int):

    for job in jobs:
        if job["id"] == job_id:
            return job
    raise HTTPException(
        status_code=404,
        detail="Job not found"
    )