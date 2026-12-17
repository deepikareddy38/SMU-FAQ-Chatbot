
import streamlit as st
from chatbot import get_answer, faqs

st.set_page_config(
    page_title="Saint Mary's University FAQ Chatbot",
    page_icon="🎓",
    layout="centered"
)

if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.title("🎓 SMU Assistant")
    st.write("Your Saint Mary's University information assistant.")

    st.metric("Total FAQs Available", len(faqs))

    st.divider()

    st.subheader("Suggested Questions")
    st.markdown("""
    - How do I register for courses?
    - How can I pay my tuition fees?
    - When are my final grades posted?
    - How do I apply for residence?
    - What is the co-operative education program?
    """)

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Main page
st.title("🎓 Saint Mary's University FAQ Chatbot")
st.write("Welcome! Ask me anything about Saint Mary's University.")
st.divider()

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
question = st.chat_input("Type your question here...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer = get_answer(question)

        st.write(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
