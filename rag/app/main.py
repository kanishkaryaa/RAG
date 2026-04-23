from fastapi import FastAPI
from app.routes.upload import router as upload_router
from app.routes.query import router as query_router
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload_router)
app.include_router(query_router)

@app.get("/")
def root():
    return {"message": "RAG API is running"}

print("UPLOAD ROUTES:", upload_router.routes)