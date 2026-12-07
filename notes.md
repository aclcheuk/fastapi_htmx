# FastAPI + HTMX
Personal notes for FastAPI + HTMX stack. Referencing this useful [YouTube video](https://www.youtube.com/watch?v=yu0TbJ2BQso) by BugBytes. <br>

## Introduction
### Benefits of FastAPI
FastAPI is a high-performance web framework for building APIs in Python.
* **Performance** - one of the fastest Python frameworks
* **Easy to Use** - has an intuitive and powerful API 
* **Automatic Documentation** - documentation is automatically created by Swagger UI
* **Type Safety** - uses Pydantic to enforce type hints and catch errors early in development

### Benefits of HTMX
HTMX handles the frontend of this tech stack
* **Simplicity** - add dynamic behaviour directly in HTML files
    * no need for complex JavaScript frameworks
* **Progressive Enhancement** - progressively and iteratively enhance application's interactivity

## Project Setup
* `python3 -m venv venv`
* `source venv/bin/venv`
* `pip install fastapi uvicorn jinja2`
* Make `main.py` - this contains the main FastAPI application and routes
* Make `/templates` directory
    * In `/templates`, add `index.html`
* Run Application with Uvicorn: `uvicorn main:app reload`
    * visit `http://127.0.0.1:8000` to view
    * should see `Hello World!`

### main.py
```python main.py
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/index/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse(name="index.html", context={}, request=request)
```

### /templates/index.html

```HTML
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>FastAPI + HTMX Demo</title>
</head>
<body>
    <p>Hello World!</p>
</body>

</html>
```

## Adding HTMX and Tailwind
In <head>, below <title> add:
```HTML
<script src="https://unpkg.com/htmx.org@1.6.1"></script>
<script src="https://cdn.tailwindcss.com"></script>
```
* First line adds HTMX and second line adds Tailwind
* Test Tailwind is working by adding some CSS to `index.html`:
    * `<p class="p-6 bg-red-500">Hello World!</p>`
    * Refresh app and check Hello world now has a red background