from fastapi import FastAPI

app = FastAPI()

@app.get('/health')
def health():
    return{"status": "woah, everything is working fine!"}