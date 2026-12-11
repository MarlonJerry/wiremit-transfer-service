from sqlalchemy import (
    Column,
    BigInteger,
    String,
    Numeric,
    DateTime,
    ForeignKey,
    CheckConstraint,
    UniqueConstraint,
    func
)

from sqlalchemy.orm import relationship

from app.database import Base

class Customer(Base):

    __tablename__ = "customers"

    id = Column(BigInteger, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False)

class Recipient(Base):
    __tablename__ = "recipients"

    id = Column(BigInteger, primary_key=True, index=True)
    customer_id = Column(BigInteger, ForeignKey("customers.id", ondelete="RESTRICT"),
                         nullable=False
    )

    __table_args__ = (
        UniqueConstraint("customer_id", "id"),
    )

class Transfer(Base):
    __tablename__ = "transfers"

    id = Column(BigInteger, primary_key=True, index=True)
    customer_id = Column(BigInteger, nullable=False)
    recipient_id = Column(BigInteger, nullable=False)

    amount = Column(Numeric(12, 2), nullable=False)
    fee = Column(Numeric(12, 2), nullable=False)
    total = Column(Numeric(12, 2), nullable=False)

    status = Column(
        String(20),
        nullable=False,
        default="PENDING"
    )

    created_at = Column(
        DateTime(timezone=True),\
        server_default=func.now()
    )

    __table_args__ = (
        CheckConstraint(
            "amount BETWEEN 10 AND 1000",

            name="valid_amount"
        ),

        CheckConstraint("fee >= 2",
                        name="valid_fee"),
        
        CheckConstraint(
            "total = amount + fee",\
            name ="valid_total" 
        ),

        CheckConstraint(
            "status IN ('PENDING', 'PAID', 'FAILED', 'CANCELLED')",
            name="valid_status"
        ),
    )         
    
