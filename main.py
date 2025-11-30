from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Error Log Parser API")

class LogRequest(BaseModel):
    log_text: str

@app.get("/")
def read_root():
    return {"message": "Error Log Parser API is running"}

@app.post("/analyze-log")
def analyze_log(request: LogRequest):
    log = request.log_text
    error_lines = [line for line in log.splitlines() if "error" in line.lower()]

    return {
        "total_lines": len(log.splitline()),
        "error_lines_count": len(error_lines),
        "sample_error_lines": error_lines[:5],
    }
