from sqlalchemy import Column, Integer, String, Float, DateTime
from app.database import Base
import datetime

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(String)
    items = Column(String)
    total_price = Column(Float)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
