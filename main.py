import os, json, time
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODELS = ["gemini-4-hydrogen"]

app = FastAPI(title="CareerProof AI")


class Profile(BaseModel):
    year: str
    interests: str
    skills: str
    goal: str
    hours: int = 10
    weeks: int = 12
    job_description: str = ""


class Answer(BaseModel):
    goal: str
    question: str
    answer: str


ANALYZE_PROMPT = """You are an expert career mentor for Indian college students.
Student profile (JSON):
__PROFILE__

Rules:
- Be specific, realistic and encouraging.
- If job_description is provided, compare the student with that real job description.
- Identify the top missing requirements from the job description.
- Every roadmap phase must produce a visible proof: GitHub project, deployed demo, portfolio page, resume bullet, or LinkedIn post.
- resume_bullets must be written in strong resume style and based on the roadmap projects/tasks.
- Roadmap must fit the student's weeks and hours per week.
- Return ONLY valid JSON, no extra text.

JSON shape:
{
  "readiness_score": 0-100 number,
  "summary": "2-3 sentence honest summary",
  "skills": [{"name": "skill", "current": 0-100, "required": 0-100}],
  "missing_requirements": ["missing item 1", "missing item 2"],
  "roadmap": [
    {
      "timeline": "Weeks 1-2",
      "focus": "...",
      "activity": "...",
      "proof": "GitHub repo with a working project and README",
      "tasks": ["specific task 1", "specific task 2", "specific task 3"]
    }
  ],
  "projects": [{"title": "...", "description": "...", "tech": "..."}],
  "resume_bullets": ["Built ... using ...", "Created ... "],
  "interview_questions": ["question 1", "question 2", "question 3"]
}
Give 5-6 skills, 4-6 roadmap phases, 3 projects, 4-5 resume bullets."""

FEEDBACK_PROMPT = """You are a strict but kind interviewer.
Target role: __GOAL__
Question: __Q__
Candidate answer: __A__

Return ONLY valid JSON:
{"score": 0-10 number, "strengths": "...", "improvements": "...", "better_answer": "a short improved answer"}"""


def ask(prompt: str):
    errors = []
    for attempt in range(2):
        for m in MODELS:
            try:
                r = client.models.generate_content(
                    model=m,
                    contents=prompt,
                    config={"response_mime_type": "application/json"},
                )
                return json.loads(r.text)
            except Exception as e:
                errors.append(f"{m}: {str(e)[:200]}")
                if "429" not in str(e):
                    time.sleep(2)
    raise HTTPException(status_code=500, detail=" | ".join(errors))

@app.post("/api/analyze")
def analyze(p: Profile):
    prompt = ANALYZE_PROMPT.replace("__PROFILE__", p.model_dump_json(indent=2))
    return ask(prompt)


@app.post("/api/feedback")
def feedback(a: Answer):
    prompt = (FEEDBACK_PROMPT.replace("__GOAL__", a.goal)
              .replace("__Q__", a.question).replace("__A__", a.answer))
    return ask(prompt)


app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def home():
    return FileResponse("static/index.html")