from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Routers Import
from app.routers.auth_router import router as auth_router
from app.routers.emission_router import router as emission_router
from app.routers.analytics_router import router as analytics_router
from app.routers.users import router as users_router
from app.routers.community_reports import router as community_reports_router
from app.routers.report import router as report_router



# ==============================
# FASTAPI APP
# ==============================

app = FastAPI(
    title="Carbon Footprint Monitoring System - MongoDB"
)


# ==============================
# CORS CONFIGURATION
# ==============================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # React connect panna allow
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==============================
# INCLUDE ROUTERS
# ==============================

app.include_router(auth_router)
app.include_router(emission_router)
app.include_router(analytics_router)
app.include_router(users_router)
app.include_router(community_reports_router)
app.include_router(report_router)

# ==============================
# ROOT API
# ==============================

@app.get("/")
async def root():
    return {"message": "MongoDB Backend Running Successfully"}