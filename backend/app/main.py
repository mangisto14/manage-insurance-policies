from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import analysis, documents, policies, tasks

app = FastAPI(
    title="Insurance AI Agent",
    description="AI-powered insurance policy management — ניהול פוליסות ביטוח",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(policies.router)
app.include_router(documents.router)
app.include_router(analysis.router)
app.include_router(tasks.router)


@app.get("/health", tags=["health"])
async def health_check() -> dict[str, str]:
    return {"status": "ok"}
