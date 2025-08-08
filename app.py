from fastapi import FastAPI, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from utils import analyze_resume

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/", response_class=HTMLResponse)
def serve_frontend():
    with open("templates/index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.get("/health")
def root():
    return {"message": "Resume Matcher is running. Visit /"}

@app.post("/match/")
async def match_resume(
    resume: UploadFile,
    job_desc: str = Form(...),
    username: str = Form("guest"),
    mandatory_skills: str = Form(""),
    optional_skills: str = Form(""),
    min_10th: int = Form(80),
    min_12th: int = Form(80),
    require_certificate: bool = Form(True)
):
    contents = await resume.read()
    resume_text = contents.decode("utf-8", errors="ignore")

    result = analyze_resume(
        resume_text,
        job_desc,
        mandatory_skills=[s.strip().lower() for s in mandatory_skills.split(",") if s.strip()],
        optional_skills=[s.strip().lower() for s in optional_skills.split(",") if s.strip()],
        min_10th=min_10th,
        min_12th=min_12th,
        require_cert=require_certificate
    )
    return JSONResponse(content=result)
