from fastapi import FastAPI

app = FastAPI(title="Collaboration Lab")


@app.get("/")
def root():
    return {"message": "Backend collaboration lab"}


@app.get("/health")
def health():
    return {"status": "healthy"}
