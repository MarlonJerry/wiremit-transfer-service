from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from decimal import Decimal

from app.database import get_db
from app.services import (
    create_customer,
    create_recipient,
    create_transfer
)

router = APIRouter()

# 1. Register a customer
@router.post("/customers")
def register_customer(
    name: str,
    email: str,
    db: Session = Depends(get_db)
):
    
    try:
        customer = create_customer(db, name, email)
        return {
            "message": "Customer registered successfully",
            "customer_id": customer.id,
            "name": customer.name,
            "email": customer.email
        }
    
    except Exception as e:
        db.rollback()
        raise
    HTTPException(status_code=400, detail=str(e))

# 2. Register a recipient
@router.post("/recipients")
def register_recipient(
    customer_id: int,
    db: Session = Depends(get_db)
):
    
    recipient = create_recipient(db, customer_id)

    return {
        "message": "Recipient registered successfully",
        "recipient_id": recipient.id, 
        "customer_id": recipient.customer_id

    }

# 3. Create a money transfer
@router.post("/transfers")
def make_transfers(
    customer_id: int,
    recipient_id: int, 
    amount: Decimal,
    db: Session = Depends(get_db)

):
    try: 
        transfer = create_transfer(
            db,
            customer_id, 
            recipient_id,
            amount
        )

        return {
            "message": "Transfer created successfully",
            "transfer_id": transfer.id,
            "amount": str(transfer.amount),
            "fee": str(transfer.fee),
            "total": str(transfer.total),
            "status": transfer.status


        }
    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
            )
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=400,
              detail=str(e)
              )

# 4. Get all transfers
@router.get("/transfers")
def get_transfers(db: Session= Depends(get_db)):

    from app.models import Transfer

    transfers=db.query(Transfer).all()

    return transfers
    

     
