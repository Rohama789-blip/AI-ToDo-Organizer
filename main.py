from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from graph import organize_tasks
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="TaskFlow AI",
    description="AI-powered task organization using Groq and LangGraph",
    version="1.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TodoRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {
        "message": "TaskFlow AI API is running.",
        "docs": "/docs",
        "endpoint": "/api/organize",
    }

def _organize(request: TodoRequest):
    try:
        result = organize_tasks(request.message)
        return {"result": result}
    except Exception as error:
        import traceback
        traceback.print_exc()
        raise HTTPException(
            status_code=500,
            detail=f"Task organization failed: {str(error)}",
        )

@app.post("/organize")
def organize(request: TodoRequest):
    return _organize(request)

@app.post("/api/organize")
def organize_api(request: TodoRequest):
    return _organize(request)
