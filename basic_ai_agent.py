### Basic AI Agent with WEB UI (Enhanced)

import streamlit as st
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.prompts import PromptTemplate
from langchain_ollama import OllamaLLM

# Load AI Model
llm = OllamaLLM(model="llama3")  # Change to another Ollama model if needed

# Initialize Memory
if "chat_history" not in st.session_state:
    st.session_state.chat_history = ChatMessageHistory()

# Define AI Chat Prompt
prompt = PromptTemplate(
    input_variables=["chat_history", "question"],
    template="Previous conversation: {chat_history}\nUser: {question}\nAI:"
)


def run_chain(question):
    # Convert chat history to text
    chat_history_text = "\n".join(
        [f"{msg.type.capitalize()}: {msg.content}" for msg in st.session_state.chat_history.messages]
    )

    # Generate AI response
    response = llm.invoke(prompt.format(chat_history=chat_history_text, question=question))

    # Save messages to memory
    st.session_state.chat_history.add_user_message(question)
    st.session_state.chat_history.add_ai_message(response)

    return response


# ---- UI Section ----
st.title("🤖 AI Chatbot with Memory")
st.write("Ask me anything below ⬇️")

# Clear history button
if st.button("🗑️ Clear Chat History"):
    st.session_state.chat_history = ChatMessageHistory()
    st.success("Chat history cleared!")

# User input box (auto-focus)
user_input = st.text_input("📝 Your Question:", key="input", placeholder="Type your message here...")

if user_input:
    response = run_chain(user_input)

    # Display last interaction in chat-style
    st.chat_message("user").write(user_input)
    st.chat_message("ai").write(response)

# Display full chat history
if st.session_state.chat_history.messages:
    st.subheader("📜 Chat History")
    for msg in st.session_state.chat_history.messages:
        with st.chat_message(msg.type):
            st.write(msg.content)



### Basic AI Agent with Memory


# from langchain_community.chat_message_histories import ChatMessageHistory
# from langchain_core.prompts import PromptTemplate
# from langchain_ollama import OllamaLLM

# # Load AI Model
# llm = OllamaLLM(model="mistral")  # Change model to "llama3" or another if needed

# # Initialize Memory
# chat_history = ChatMessageHistory()  # Stores user-AI conversation history

# # Define AI Chat Prompt
# prompt = PromptTemplate(
#     input_variables=["chat_history", "question"],
#     template="Previous conversation: {chat_history}\nUser: {question}\nAI:"
# )

# # Function to run AI chat with memory
# def run_chain(question):
#     # Retrieve chat history manually
#     chat_history_text = "\n".join([f"{msg.type.capitalize()}: {msg.content}" for msg in chat_history.messages])

#     # Run the AI response generation
#     response = llm.invoke(prompt.format(chat_history=chat_history_text, question=question))

#     # Store new user input and AI response in memory
#     chat_history.add_user_message(question)
#     chat_history.add_ai_message(response)

#     return response

# # Interactive CLI Chatbot
# print("\n🤖 AI Chatbot with Memory")
# print("Type 'exit' to stop.")

# while True:
#     user_input = input("\n📝 You: ")
#     if user_input.lower() == "exit":
#         print("\n👋 Goodbye!")
#         break

#     ai_response = run_chain(user_input)
#     print(f"\n🤖 AI: {ai_response}")




### Basic AI Agent

# from langchain_ollama import OllamaLLM

# # Load AI Model from Ollama
# llm = OllamaLLM(model="mistral")

# print("\n Welcome to your AI Agent! Ask me anything.")
# while True:
# 	question = input("Your Question (or type 'exit' to stop): ")
# 	if question.lower() == 'exit':
# 		print("Goodbye!")
# 		break
# 	response = llm.invoke(question)
# 	print("\n AI Response: ", response)