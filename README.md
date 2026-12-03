# AI Job Recommendation Agent
An AI-powered job recommendation API that analyzes a candidate's PDF resume, extracts relevant skills, and suggests suitable jobs using semantic search and skill matching.
## What It Can Do
- **PDF Resume Upload:** Accepts PDF resumes and extracts their text.
- **Resume Analysis:** Uses an LLM to identify skills from resume content.
- **Semantic Search:** Uses Sentence Transformers to generate embeddings and find relevant job descriptions.
- **Skill Matching:** Compares candidate skills against job requirements.
- **Job Ranking:** Combines semantic similarity and skill matching to rank recommendations.
- **AI Explanations:** Uses an LLM to explain why each job was recommended.
- **REST API:** Provides endpoints through FastAPI.
- **SQLite Database:** Stores sample job records.
- **Docker Support:** Packages the application and its dependencies into a Docker image.

## Technology Stack
| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| AI / LLM | Groq API |
| Embeddings | Sentence Transformers |
| Semantic Search | Vector embeddings and similarity matching |
| Database | SQLite |
| Resume Processing | PyPDF |
| API Documentation | Swagger UI |
| Containerization | Docker |

## How the Project Works

1. The candidate uploads a PDF resume through the API.
2. The application validates the PDF and extracts its text.
3. The LLM identifies relevant candidate skills.
4. Sentence Transformers generate embeddings for the resume and job descriptions.
5. Semantic search finds relevant job records.
6. Skill matching helps refine the ranking.
7. The LLM generates explanations for the recommendations.
8. FastAPI returns the results as a JSON response.

## Project Structure

```text
AI-Job-Recommendation-Agent/
│
├── main.py
├── resume_api.py
├── resume_parser.py
├── skill_extractor.py
├── rag_agent.py
├── semantic_search.py
├── embedding_model.py
├── database.py
├── tool_calling.py
├── agent_memory.py
├── resume_recommendation.py
├── structured_output.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
├── .env.example
└── README.md
```

## Prerequisites

- Python 3.12
- Git
- Docker Desktop (for running with Docker)
- A Groq API key

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/omkareswarich/AI-Job-Recommendation-Agent.git
cd AI-Job-Recommendation-Agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables
Create a `.env` file in the project root using `.env.example` as a template.

Add your Groq API key:

```env
GROQ_API_KEY=your_actual_groq_api_key
```

Never commit your `.env` file or expose your API key publicly.

### 5. Initialize the database
```bash
python database.py
```

### 6. Run the application

```bash
python -m uvicorn main:app --reload
```
The API will be available at:

http://127.0.0.1:8000

## API Documentation

FastAPI provides interactive API documentation through Swagger UI.

Open:

http://127.0.0.1:8000/docs

### Main Endpoints
| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome endpoint |
| GET | `/health` | Health check |
| GET | `/jobs` | Retrieve available jobs |
| GET | `/jobs/{job_id}` | Retrieve a job by ID |
| POST | `/recommend/resume` | Upload a PDF resume and receive job recommendations |

### Resume Recommendation
Upload a PDF resume using the `POST /recommend/resume` endpoint through Swagger UI.

The API returns:

- Extracted candidate skills
- Recommended jobs
- Matching skills
- Missing skills
- Recommendation scores
- AI-generated explanations

## Run with Docker

### 1. Build the Docker image
```powershell
docker build -t ai-job-recommendation-agent:1.0 .
```

### 2. Create Docker volumes
```powershell
docker volume create ai-job-db
docker volume create ai-job-hf-cache
```

### 3. Run the container
```powershell
docker run --name ai-job-recommendation-agent -p 8000:8000 --env-file .env -e DATABASE_PATH=/app/data/jobs.db -v ai-job-db:/app/data -v ai-job-hf-cache:/root/.cache/huggingface ai-job-recommendation-agent:1.0
```

### 4. Access the API
Open:

http://localhost:8000/docs

### 5. Stop and restart the container
Stop:

```powershell
docker stop ai-job-recommendation-agent
```

Start again:

```powershell
docker start ai-job-recommendation-agent
```
Docker named volumes preserve the SQLite database and Hugging Face model cache independently of the container.

## Current Scope and Limitations
- The application currently uses sample job records stored in SQLite.
- It does not retrieve live job listings from external job portals.
- Only PDF resumes up to 5 MB are accepted.
- Scanned PDFs requiring OCR are not supported by the current text-extraction workflow.
- A Groq API key and internet connection are required for LLM requests and initial model downloads.
- The project has been tested locally and with Docker; public cloud deployment is not included.

## Future Improvements
- Integrate live job listing APIs.
- Add user authentication.
- Support additional resume formats.
- Improve recommendation ranking.
- Add a web-based frontend.
- Deploy the API to a cloud platform.

## Author
Developed as an AI and backend development project using Python, FastAPI, LLMs, semantic search, and Docker.
