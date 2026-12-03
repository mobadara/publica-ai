from fastapi import FastAPI, Depends, status, HTTPException
from openai import models
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app import models
from app.schemas import CustomerOut
from app.models import Customer

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
@app.get("/")
def root():
    return {"message": "Welcome to the Customer API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

        
@app.get("/customers", response_model=list[CustomerOut])
def get_all_customers(db: Session = Depends(get_db)):
    result = db.query(Customer).all()
    if not result:
        raise HTTPException(status_code=404, detail="No customers found")
    return result


@app.get("/customers/{customer_id}", response_model=CustomerOut)
def get_customer_by_id(customer_id: int, db: Session = Depends(get_db)):
    result = db.query(Customer).filter(Customer.id == customer_id).first()
    if not result:
        raise HTTPException(status_code=404, detail="Customer not found")
    return result


