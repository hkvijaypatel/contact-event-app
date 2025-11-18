import os

# Full project structure and file content
project_files = {
    # Backend files
    "backend/app/__init__.py": "",
    "backend/app/main.py": """from fastapi import FastAPI
from app.routes import guests, events, notifications, analytics
from app.database import Base, engine

# Create all tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Guest & Event Management API")

app.include_router(guests.router, prefix="/guests", tags=["Guests"])
app.include_router(events.router, prefix="/events", tags=["Events"])
app.include_router(notifications.router, prefix="/notifications", tags=["Notifications"])
app.include_router(analytics.router, prefix="/analytics", tags=["Analytics"])
""",
    "backend/app/database.py": """from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:password@db:5432/guestdb")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
""",
    "backend/app/models.py": """from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class Guest(Base):
    __tablename__ = "guests"
    guest_id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String)
    last_name = Column(String)
    email = Column(String, unique=True, index=True)
    phone_number = Column(String)
    address = Column(String)
    company_name = Column(String)
    title = Column(String)
    karyakar_assigned = Column(String)
    poc = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    events = relationship('EventGuest', back_populates='guest')

class Event(Base):
    __tablename__ = 'events'
    event_id = Column(Integer, primary_key=True, index=True)
    event_name = Column(String)
    event_description = Column(String)
    event_date = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    guests = relationship('EventGuest', back_populates='event')

class EventGuest(Base):
    __tablename__ = 'event_guests'
    id = Column(Integer, primary_key=True, index=True)
    guest_id = Column(Integer, ForeignKey('guests.guest_id'))
    event_id = Column(Integer, ForeignKey('events.event_id'))
    status = Column(String, default='invited')

    guest = relationship('Guest', back_populates='events')
    event = relationship('Event', back_populates='guests')
""",
    "backend/requirements.txt": "fastapi\nuvicorn\nsqlalchemy\npydantic\npsycopg2-binary\npandas\nsendgrid\ntwilio\n",
    "backend/Dockerfile": """FROM python:3.11-slim
WORKDIR /app
COPY . /app
RUN pip install --upgrade pip
RUN pip install -r requirements.txt
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
""",
    # Frontend files
    "frontend/public/index.html": """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Contact Event App</title>
</head>
<body>
    <div id="root"></div>
</body>
</html>
""",
    "frontend/src/App.jsx": """import React from 'react';
import Guests from './pages/Guests';
import Events from './pages/Events';
import Analytics from './pages/Analytics';

function App() {
  return (
    <div>
      <h1>Contact & Event Management</h1>
      <Guests />
      <Events />
      <Analytics />
    </div>
  );
}

export default App;
""",
    "frontend/src/index.jsx": """import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App';

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(<App />);
""",
    "frontend/src/pages/Guests.jsx": """import React from 'react';

function Guests() {
  return <div><h2>Guests Page</h2></div>;
}

export default Guests;
""",
    "frontend/src/pages/Events.jsx": """import React from 'react';

function Events() {
  return <div><h2>Events Page</h2></div>;
}

export default Events;
""",
    "frontend/src/pages/Analytics.jsx": """import React from 'react';

function Analytics() {
  return <div><h2>Analytics Dashboard</h2></div>;
}

export default Analytics;
""",
    "frontend/package.json": """{
  "name": "frontend",
  "version": "1.0.0",
  "private": true,
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-scripts": "5.0.1"
  },
  "scripts": {
    "start": "react-scripts start",
    "build": "react-scripts build"
  }
}""",
    "frontend/Dockerfile": """FROM node:20-alpine
WORKDIR /app
COPY package.json yarn.lock ./
RUN yarn install
COPY . .
CMD ["yarn", "start"]
""",
    # Docker compose
    "docker-compose.yml": """version: '3.9'
services:
  db:
    image: postgres:15
    environment:
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: password
      POSTGRES_DB: guestdb
    ports:
      - '5432:5432'
    volumes:
      - db_data:/var/lib/postgresql/data

  backend:
    build: ./backend
    ports:
      - '8000:8000'
    depends_on:
      - db
    environment:
      DATABASE_URL: postgresql://postgres:password@db:5432/guestdb

  frontend:
    build: ./frontend
    ports:
      - '3000:3000'
    depends_on:
      - backend

volumes:
  db_data:
""",
    # Sample data
    "sample_data/guests_sample.csv": """first_name,last_name,email,phone_number,address,company_name,title,karyakar_assigned,poc
John,Doe,john.doe@example.com,+1234567890,123 Street,ABC Corp,Manager,Ravi,Anil
Jane,Smith,jane.smith@example.com,+1234567891,456 Avenue,XYZ Ltd,Director,Sita,Manish
""",
    "sample_data/events_sample.csv": """event_name,event_description,event_date
Annual Meeting,Company yearly meeting,2025-12-20
Tech Workshop,Workshop on Cloud & DevOps,2025-11-25
""",
    # README
    "README.md": "# Contact Event App\nDockerized full-stack Guest & Event Management App."
}

# Create directories and files
for path, content in project_files.items():
    dir_path = os.path.dirname(path)
    if dir_path != "" and not os.path.exists(dir_path):
        os.makedirs(dir_path)
    with open(path, "w") as f:
        f.write(content)

print("All project files and directories created successfully!")

