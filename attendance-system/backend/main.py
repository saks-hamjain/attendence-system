import uvicorn
from fastapi import FastAPI
from backend.routes import auth, attendance, timetable, substitution, analytics

app = FastAPI()

# Include routers
app.include_router(auth.router)
app.include_router(attendance.router)
app.include_router(timetable.router)
app.include_router(substitution.router)
app.include_router(analytics.router)

if __name__ == "__main__":
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
