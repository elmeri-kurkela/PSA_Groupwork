from fastapi import FastAPI, Depends, HTTPException, status, APIRouter
from sqlalchemy import text
from sqlalchemy.orm import Session

from shared.database.database import get_db

from comic_catalogue.api.routes import router as catalogue_router
from comic_catalogue.api.error_handlers import (
    register_error_handlers as register_catalogue_errors,
)

from ordering.api.routes import router as ordering_router
from ordering.api.error_handlers import (
    register_error_handlers as register_ordering_errors,
)


app = FastAPI(
    title="Secondhand Comic Bookstore API",
    description="REST API for a secondhand comic bookstore",
    version="1.0.0",
)

api_v1=APIRouter(prefix="/api/v1")

@api_v1.get("/health")
def health_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected",
        }
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database connection unavailable"
        )
api_v1.include_router(catalogue_router)
api_v1.include_router(ordering_router)

app.include_router(api_v1)

register_catalogue_errors(app)
register_ordering_errors(app)