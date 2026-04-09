import streamlit as st
import requests

# Page Config
st.set_page_config(page_title="Bebinca-Bot 2.0", page_icon="🌴")
st.title("🌴 Bebinca-Bot: Order Now")

# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display Chat History
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User Input
if prompt := st.chat_input("I want a Chicken Cafreal Burger..."):
    # Add user message to UI
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Call Backend with Error Handling
    try:
        response = requests.post(
            "http://localhost:8080/chat", 
            json={"session_id": "sanga_order", "message": prompt},
            timeout=15
        )
        
        # Check if the backend responded correctly
        if response.status_code == 200:
            data = response.json()
            reply = data.get("reply", "Arre! The kitchen is silent.")
        else:
            # This handles cases where the backend crashes (500 error)
            reply = f"⚠️ Backend Error ({response.status_code}): Check your Uvicorn terminal for the traceback!"
            
    except requests.exceptions.ConnectionError:
        reply = "❌ Connection Refused: Is the Backend (Uvicorn) running on port 8080?"
    except Exception as e:
        reply = f"❌ Unexpected Error: {str(e)}"

    # Add assistant response to UI
    with st.chat_message("assistant"):
        st.markdown(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})
