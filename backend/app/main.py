from fastapi import FastAPI
from app.routes import guests, events, notifications, analytics
from app.database import Base, engine

# Create all tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Guest & Event Management API")

app.include_router(guests.router, prefix="/guests", tags=["Guests"])
app.include_router(events.router, prefix="/events", tags=["Events"])
app.include_router(notifications.router, prefix="/notifications", tags=["Notifications"])
app.include_router(analytics.router, prefix="/analytics", tags=["Analytics"])
