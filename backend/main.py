from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from . import database, models
from pydantic import BaseModel

database.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="HealthTrack API", version="1.0.0")

class HealthMetricCreate(BaseModel):
    user_id: int
    heart_rate: float
    blood_pressure: str
    risk_score: float

class HealthMetricResponse(HealthMetricCreate):
    id: int
    class Config:
        from_attributes = True

@app.get("/")
def read_root():
    return {"message": "Welcome to HealthTrack API"}

@app.post("/metrics/", response_model=HealthMetricResponse)
def create_metric(metric: HealthMetricCreate, db: Session = Depends(database.get_db)):
    db_metric = models.HealthMetric(**metric.dict())
    db.add(db_metric)
    db.commit()
    db.refresh(db_metric)
    return db_metric

@app.get("/metrics/", response_model=List[HealthMetricResponse])
def get_metrics(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    metrics = db.query(models.HealthMetric).offset(skip).limit(limit).all()
    return metrics
