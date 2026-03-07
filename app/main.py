from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.visitor_routes import router
from app.routes.admin_routes import router as admin_router
from app.routes.state_head_routes import router as state_head_router
from app.routes.feedback_routes import router as feedback_router
from app.routes.distributor_routes import router as distributor_router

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
app.include_router(state_head_router)
app.include_router(feedback_router)
app.include_router(distributor_router)

@app.get("/")
def root():
    return {"status": "Backend Running 🚀"}