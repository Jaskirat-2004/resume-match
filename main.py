# ================================ IMPORTS ================================
from fastapi import FastAPI, Request, Form, File, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
# ================================ FUNCTIONS ================================
from config import (display, ALL_SKILLS, SKILLS_BY_DOMAIN)
from parser import (pdf_to_text, normalise)
from analyzer import (count_keywords, score, weighted_score, missed_matched_keywords)
from errors import (ResumeError,FileTooLargeError)
from handlers import (register_handlers)
# ================================ LOGGER SETUP ================================
from logging import (basicConfig, INFO, getLogger) 
basicConfig(level=INFO, format="[LOG] JS ===== [%(asctime)s] [%(levelname)s] [%(name)s] -> %(message)s ===== JS")
logger = getLogger(__name__)
logger.info("APPLICATION STARTED")
# ================================ FASTAPI APP ================================

my_app = FastAPI()
templates = Jinja2Templates(directory = "templates")
templates.env.filters["display"] = display
my_app.mount("/static", StaticFiles(directory="static"), name="static")

# ================================ EXCEPTION HANDLER ================================

register_handlers(my_app, templates)

# ================================ HEALTH ROUTE ================================

@my_app.get("/health")
def health():
    return {"OWNER": "JASKIRAT", "PROJECT": "RESUME-MATCH"}

# ================================ ROOT ROUTE ================================

@my_app.get("/")
def root(request:Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
    )
    
# ================================ RESULT ROUTE ================================

@my_app.post("/result",response_class=HTMLResponse)
def result(request:Request, jd:str=Form(...), resume:UploadFile=File(...)):

    request.state.jd = jd

    # SIZE CHECK (in MB)
    if resume.size is not None and (resume.size) > 5*10**6:
        raise FileTooLargeError((resume.size)/10**6)

    # RESUME
    resume_data = pdf_to_text(resume.file.read())
    cleaned_resume = normalise(resume_data)
    resume_count = count_keywords(cleaned_resume)

    # JD
    cleaned_jd = normalise(jd)
    jd_count = count_keywords(cleaned_jd)

    # CONTEXT
    similarity_score = score(jd_count, resume_count)
    weighted = weighted_score(jd_count, resume_count)
    missed_list, matched_list = missed_matched_keywords(jd_count, resume_count,)

    logger.info("RESUME SCANNED | SCORE {%s}", similarity_score)

    return templates.TemplateResponse(
        request = request,
        name = "result.html",
        context = {
            "jd_count":jd_count,
            "score":similarity_score,
            "weighted":weighted,
            "missing":missed_list,
            "matching":matched_list,
            }
    )

# ================================ SKILLS ROUTE ================================

@my_app.get("/skills", response_class=HTMLResponse)
def skills(request:Request):
    return templates.TemplateResponse(
        request = request,
        name = "skills.html",
        context = {
            "domains": SKILLS_BY_DOMAIN,
            "total": len(ALL_SKILLS),
        }
    )

# =======================================================================================


