# FastAPI + HTMX
Personal notes for FastAPI + HTMX stack. Referencing this useful [article](https://dev.to/jaydevm/fastapi-and-htmx-a-modern-approach-to-full-stack-bma). <br>

## Introduction
### Benefits of FastAPI
* **Performance** - one of the fastest Python frameworks
* **Easy to Use** - has an intuitive and powerful API 
* **Automatic Documentation** - documentation is automatically created by Swagger UI
* **Type Safety** - uses Pydantic to enforce type hints and catch errors early in development

### Benefits of HTMX
* **Simplicity** - add dynamic behaviour directly in HTML files
    * no need for complex JavaScript frameworks
* **Progressive Enhancement** - progressively and iteratively enhance application's interactivity

## Project Setup
* `python3 -m venv venv`
* `source venv/bin/venv`
* `pip install fastapi uvicorn jinja2 python-multipart`
* Make `main.py` - this contains the main FastAPI application and routes

### main.py
```python main.py
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# Dummy datastore
items = ["Item 1", "Item 2"]

@app.get("/", response_class=HTMLResponse)
def get_items(request: Request):
    return templates.TemplateResponse("items.html", {"request": request, "items": items})

@app.post("/add-item")
def add_item(request: Request, item: str = Form(...)):
    items.append(item)
    return templates.TemplateResponse("partials/item.html", {"request": request, "item": item})
```