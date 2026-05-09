import streamlit as st
import time



def get_chatbot_response(user_input):
    """
    Core function that implements rule-based logic.
    Fulfills key concept: "if-elif" and "input/output" (data flow).
    """
    processed_input = user_input.strip().lower()

    if processed_input == "hello":
        response = "Hi!"
    elif processed_input == "how are you":
        response = "I'm fine, thanks!"
    elif processed_input == "bye":
        response = "Goodbye!"
    else:
        response = f"I only understand 'hello', 'how are you', or 'bye'."
        
    return response



st.set_page_config(page_title="Simple Chatbot")
st.title("Rule-Based Chatbot")
st.write("Type 'hello', 'how are you', or 'bye' to chat with the bot.")


if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Say something..."):
    
    with st.chat_message("user"):
        st.markdown(prompt)
    
    
    st.session_state.messages.append({"role": "user", "content": prompt})

    
    bot_reply = get_chatbot_response(prompt)

    
    with st.chat_message("assistant"):
        # Simulating the typing delay from your Flask code
        time.sleep(0.6) 
        st.markdown(bot_reply)
    
    
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})