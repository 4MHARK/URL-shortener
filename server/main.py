from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, HttpUrl
from fastapi.responses import RedirectResponse
from fastapi.middleware.cors import CORSMiddleware
import random
import string

app = FastAPI()
links = {}

class URLRequest(BaseModel):
    url: HttpUrl

def generate_code():
    characters = string.ascii_letters + string.digits
    picked = random.choices(characters, k=6)
    code = "".join(picked)
    return code

@app.get("/")
def home():
    return {"message": "I am alive"}

@app.post("/shorten")
def shorten(request: URLRequest):
    code = generate_code()                 
    while code in links:                   
        code = generate_code()             
    links[code] = str(request.url)         
    return {"short_url": f"http://127.0.0.1:8000/{code}"}

@app.get("/{code}")
def go(code: str):
    if code not in links:
        raise HTTPException(status_code = 404, detail = "Link not found")
    long_url = links[code]
    return RedirectResponse(long_url)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],  # your page's address
    allow_methods=["*"],                      # any kind of request
    allow_headers=["*"],                      # any extra details
)