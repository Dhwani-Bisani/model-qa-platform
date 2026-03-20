from fastapi import FastAPI

app = FastAPI(title="Model QA Platform")

@app.get("/health")
def health():
    return {"status": "ok"}
