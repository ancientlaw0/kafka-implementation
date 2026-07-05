from fastapi import APIRouter, Form
from app.producer import publish_trace
from fastapi.responses import RedirectResponse

from fastapi import Request
from fastapi.templating import Jinja2Templates

router = APIRouter()

@router.post("/trace")
def create_trace(
    model: str = Form(...),
    latency: int = Form(...),
    prompt: str = Form(...)
):
    publish_trace(model, latency, prompt)

    return RedirectResponse(
        url="/",
        status_code=303
    )



templates = Jinja2Templates(directory="app/html")   # or app/templates

@router.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )