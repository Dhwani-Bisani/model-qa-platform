from fastapi import FastAPI

app = FastAPI(title="Model QA Platform")

@app.get("/health")
def health():
    return {"status": "ok"}


# @app.get("/dashboard")
# def dashboard():
#     return {"data": {"name": "DB", "dob": "1996"}}
