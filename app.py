import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()

# LangSmith Tracing
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_PROJECT"] = "Q&A Chatbot With GROQ"

# ✅ Correct Prompt Template
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant. Please respond to the user queries."),
        ("user", "Question: {question}"),
    ]
)


def generate_response(question, api_key, model_name, temperature, max_tokens):
    # ✅ Proper Groq LLM initialization
    llm = ChatGroq(
        groq_api_key=api_key,
        model=model_name,
        temperature=temperature,
        max_tokens=max_tokens,
    )

    output_parser = StrOutputParser()
    chain = prompt | llm | output_parser

    return chain.invoke({"question": question})


# -------- Streamlit UI --------

st.title("LangChain + Groq Q&A Chatbot")

api_key = st.sidebar.text_input("Enter your Groq API Key", type="password")

model_name = st.sidebar.selectbox(
    "Select the GROQ Model",
    ["llama-3.3-70b-versatile", "llama-3.1-8b-instant"],
)

temperature = st.sidebar.slider(
    "Temperature", min_value=0.0, max_value=1.0, value=0.7
)

max_tokens = st.sidebar.slider(
    "Max Tokens", min_value=50, max_value=300, value=150
)

st.write("Go ahead and ask any question")
user_input = st.text_input("Ask your question")

if st.button("Generate Response"):
    if api_key and user_input:
        response = generate_response(
            user_input, api_key, model_name, temperature, max_tokens
        )
        st.write(response)
    else:
        st.warning("Please provide API key and question.")
