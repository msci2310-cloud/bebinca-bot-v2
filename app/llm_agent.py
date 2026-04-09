import vertexai
from vertexai.generative_models import GenerativeModel
from app.menu_manager import menu_manager

vertexai.init(project="protean-smile-492504-c1", location="asia-south1")

def generate_bot_response(user_message: str):
    menu = menu_manager.get_context_string()
    
    system_prompt = f"""
    You are 'Bebinca-Bot', a Goan fast food assistant.
    MENU:
    {menu}
    
    INSTRUCTIONS:
    1. If a user picks items, confirm the items and total price.
    2. Use Goan flair ('Arre', 'Cheers').
    3. IMPORTANT: When a user confirms they want to order, end your response with: 
       'ORDER_DATA: [Items] | TOTAL: [Price]'
    """
    
    model = GenerativeModel("gemini-2.5-flash")
    response = model.generate_content(f"{system_prompt}\n\nCustomer: {user_message}")
    return response.text
