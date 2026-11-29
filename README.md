# CareerProof AI

**Don't just plan your career — prove you're ready.**

CareerProof AI is an AI-powered career guide for students. It compares your skills with a real job description, finds the gaps, and builds a proof-based roadmap where every phase ends with visible proof like a GitHub project, live demo or resume bullet.

🔗 **Live Demo:** https://careerproof-ai-7skx.onrender.com
🎥 **Demo Video:** https://drive.google.com/file/d/14S0p4uBe4YoPsEjXhfeKAJuB23Ku2i4G/view?usp=sharing





> Note: The app is hosted on a free plan, so the first load may take up to 60 seconds.

## Features
- Readiness score (0-100) based on your profile
- Job Description gap analysis with missing requirements
- Skill gap bars (current vs required)
- Proof-based roadmap with task checklist and progress tracker
- Project ideas matched to your goal
- Resume-ready achievement bullets
- AI interview practice with feedback and a better answer

## Tech Stack
Python, FastAPI, Google Gemini API, HTML, CSS, JavaScript

## Setup
1. Clone the repo
2. `pip install -r requirements.txt`
3. Create a `.env` file: `GEMINI_API_KEY=your_key`
4. Run: `uvicorn main:app --reload`
5. Open http://127.0.0.1:8000