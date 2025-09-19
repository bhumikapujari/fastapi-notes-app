from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.openapi.utils import get_openapi
from fastapi.security import APIKeyHeader
from app import models
from app.database import engine
from app.routers import notes, user

app = FastAPI()

# Create tables
models.Base.metadata.create_all(bind=engine)

# Include routers
app.include_router(user.router)
app.include_router(notes.router)

# Global error handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    print("Unhandled error:", exc)
    return JSONResponse(status_code=500, content={"detail": "Internal server error"})

# Swagger UI customization
api_key_scheme = APIKeyHeader(name="Authorization")

def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title="Notes API",
        version="1.0.0",
        description="JWT-authenticated notes API",
        routes=app.routes,
    )
    openapi_schema["components"]["securitySchemes"] = {
        "BearerAuth": {
            "type": "apiKey",
            "in": "header",
            "name": "Authorization"
        }
    }
    for path in openapi_schema["paths"].values():
        for method in path.values():
            method["security"] = [{"BearerAuth": []}]
    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    print("Unhandled error:", exc)
    return JSONResponse(status_code=500, content={"detail": "Internal server error"})