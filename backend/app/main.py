from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import search, documents, evaluation, rag

app = FastAPI(title="Semantic Search RAG API", version="1.0.0")

# CORS middleware - allows frontend to call backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],  # React dev servers
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include all API routers
app.include_router(search.router)
app.include_router(documents.router)
app.include_router(evaluation.router)
app.include_router(rag.router)

@app.get("/")
async def root():
    return {"message": "Semantic Search RAG API is running"}

@app.get("/health")
async def health():
    return {"status": "healthy"}