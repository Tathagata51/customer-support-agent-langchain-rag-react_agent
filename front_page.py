import streamlit as st
from chat_bot_functionality.agents import take_query

if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []

st.write("Customer support agent")

# Display chat history
for chat in st.session_state["chat_history"]:
    with st.chat_message("user"):
        st.write(chat["input"])
    with st.chat_message("assistant"):
        st.write(chat["output"])

# Input box at the bottom
if prompt := st.chat_input("What is your query"):
    # Add user message to chat history immediately
    with st.chat_message("user"):
        st.write(prompt)

    # Get response from agent
    answer = take_query(prompt, st.session_state["chat_history"])

    # Display assistant response immediately
    with st.chat_message("assistant"):
        st.write(answer["chat_history"]["output"])

    # Update session state
    st.session_state["chat_history"].append(answer["chat_history"])