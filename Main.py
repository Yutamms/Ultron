from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Any, Dict, Optional

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Payload(BaseModel):
    id: str
    intent: str
    mode: str
    status: str
    action_payload: Optional[Dict[str, Any]] = None
    metadata: Optional[Dict[str, Any]] = None

@app.post("/execute")
async def execute_payload(payload: Payload):
    print(f"Received payload: {payload.dict()}")
    return {"status": "success"}
