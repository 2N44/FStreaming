from fastapi import FastAPI
from api.workflow import router as workflow_router
from api.authentication import router as authentication_router

def create_app() -> FastAPI:
    """Application factory"""
    app = FastAPI(
        title="FStreaming API",
        description="API for downloading music",
        version="1.0.0"
    )
    
    # Create and include routers
    app.include_router(workflow_router)
    app.include_router(authentication_router)
    
    return app

app = create_app()