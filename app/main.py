from fastapi import FastAPI
from pydantic import BaseModel
from app.database import SessionLocal, engine, Base
from app.models import Order
from app.llm_agent import generate_bot_response

# Create SQL table on startup
Base.metadata.create_all(bind=engine)

app = FastAPI()

class ChatRequest(BaseModel):
    message: str
    session_id: str

@app.post("/chat")
async def chat_endpoint(data: ChatRequest):
    ai_reply = generate_bot_response(data.message)
    
    # Check if the AI has triggered an order
    if "ORDER_DATA:" in ai_reply:
        try:
            order_part = ai_reply.split("ORDER_DATA:")[1].strip()
            items, price_str = order_part.split("| TOTAL:")
            price = float(price_str.strip().replace('$', ''))

            # Save to SQL
            db = SessionLocal()
            new_order = Order(customer_id=data.session_id, items=items.strip(), total_price=price)
            db.add(new_order)
            db.commit()
            db.close()
            
            return {"reply": f"Kitchen has received your order! (ID: {new_order.id})\n\n" + ai_reply}
        except:
            pass # Handle parsing errors silently
            
    return {"reply": ai_reply}
