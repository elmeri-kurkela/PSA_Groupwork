from fastapi import FastAPI

app = FastAPI(
    title="Secondhand Comic Bookstore API",
    description="REST API for a secondhand comic bookstore",
    version="1.0.0",
)


@app.get("/api/v1/health")
def health_check():
    return {"status": "healthy"}