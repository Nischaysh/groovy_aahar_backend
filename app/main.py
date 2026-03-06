from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.visitor_routes import router
from app.routes.admin_routes import router as admin_router

app = FastAPI(title="Groovy Aahar Event Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)
app.include_router(admin_router)

@app.get("/")
def root():
    return {"status": "Backend Running 🚀"}