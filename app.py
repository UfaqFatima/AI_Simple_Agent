import os
import streamlit as st
from dotenv import load_dotenv
from openai import AsyncOpenAI
import asyncio

from agents import Agent, OpenAIChatCompletionsModel, Runner

load_dotenv()

client = AsyncOpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

st.set_page_config(page_title="AI Assistant",)
st.title(" AI_Based_Chatbot ")

# Session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display past chat messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
if prompt := st.chat_input("Ask me anything..."):
    # Show user message
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    async def run_agent():
        agent = Agent(
            name=" Helpful Assistant",
            instructions="You are a helpful assistant.",
            model=OpenAIChatCompletionsModel(
                model="gemini-2.0-flash",
                openai_client=client
            ),
        )
        result = await Runner.run(agent, prompt)
        return result.final_output

    response = asyncio.run(run_agent())

    with st.chat_message("assistant"):
        st.markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})
