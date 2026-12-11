from sqlalchemy.orm import Session
from decimal import Decimal 

from app.models import Customer, Recipient, Transfer 

def create_customer(db: Session, name:str, email:str):
    customer = Customer(
        name=name,\
        email=email
    )

    db.add(customer)
    db.commit()
    db.refresh(customer)

    return customer

def create_recipient(db: Session, customer_id: int):
    recipient = Recipient(
        customer_id=customer_id
    )

    db.add(recipient)
    db.commit()
    db.refresh(recipient)

    return recipient

def calculate_transfer_fee(amount: Decimal):
    return Decimal("2.00")

def create_transfer(
        db: Session,
        customer_id: int,
        recipient_id: int, 
        amount: Decimal
):
    if amount < 10 or amount > 1000 :
        raise ValueError("amount must be between 10 and 1000")
    
    fee = calculate_transfer_fee(amount)
    total = amount + fee

    transfer = Transfer(
        customer_id=customer_id,
        recipient_id=recipient_id,
        amount=amount,
        fee=fee,
        total=total,
        status='PENDING'
    )

    db.add(transfer)
    db.commit()
    db.refresh(transfer)

    return transfer 
