from fastapi import FastAPI
from .config import UPLOAD_DIR

app = FastAPI(title="Graphghan Designer API")

@app.get("/health")
def health_check():
    """Liveness check for hosting."""
    return {"status": "ok", "upload_dir_exists": UPLOAD_DIR.exists()}

# Include API routers here later
# from .api import images, preview, export
# app.include_router(images.router, prefix="/images", tags=["images"])
# app.include_router(preview.router, prefix="/preview", tags=["preview"])
# app.include_router(export.router, prefix="/export", tags=["export"])