from fastapi import FastAPI

app = FastAPI(title="Lab 1 - HTTP Server")

@app.get("/")
def read_root():
    return {"message": "Hello from Docker!"}

@app.get("/health")
def health_check():
    return {"status": "ok"}
