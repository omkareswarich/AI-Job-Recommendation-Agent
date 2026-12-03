from io import BytesIO
from fastapi import APIRouter, UploadFile, File, HTTPException
from pypdf import PdfReader
from skill_extractor import extract_skills
from rag_agent import get_job_recommendations

router = APIRouter()

@router.post("/recommend/resume")
async def recommend_from_resume(
    file: UploadFile = File(...)
):

    # Validate the uploaded file extension
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF resumes are accepted."
        )

    # Read uploaded file into memory
    contents = await file.read()

    # Validate PDF signature
    if not contents.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="The uploaded file is not a valid PDF."
        )

    # Limit upload size to 5 MB
    if len(contents) > 5 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="PDF file size must not exceed 5 MB."
        )
    try:

        # Read PDF directly from memory
        pdf_reader = PdfReader(BytesIO(contents))

        resume_text = ""

        for page in pdf_reader.pages:

            page_text = page.extract_text()

            if page_text:
                resume_text += page_text + "\n"

        if not resume_text.strip():
            raise HTTPException(
                status_code=422,
                detail="No readable text found in the PDF."
            )

        # Extract skills using Groq
        candidate_skills = extract_skills(resume_text)

        if not candidate_skills:
            raise HTTPException(
                status_code=422,
                detail="No skills could be extracted from the resume."
            )

        # Generate candidate query
        candidate_query = (
            "Find suitable jobs for a candidate with "
            + ", ".join(candidate_skills)
        )

        # Generate job recommendations
        recommendations = get_job_recommendations(
            candidate_query,
            candidate_skills
        )

        return {
            "filename": file.filename,
            "extracted_skills": candidate_skills,
            "recommendations": recommendations
        }
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to process the resume. Please try again."
        )
    finally:
        await file.close()