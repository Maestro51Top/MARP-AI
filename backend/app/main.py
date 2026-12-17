from fastapi import FastAPI

app = FastAPI(
    title="MARP AI",
    description="Multi-Agent Research Platform",
    version="0.1.0",
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to MARP AI",
        "platform": "Multi-Agent Research Platform",
        "version": "0.1.0",
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "platform": "MARP AI",
        "backend": "operational",
    }
