from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/index/", response_class=HTMLResponse) # Tells FastAPI to return an HTML response using the specified template
def index(request: Request):
    return templates.TemplateResponse(name="index.html", context={}, request=request)