# 🚀 GenAI Chatbot using LangChain + Groq (LLaMA3)

This project demonstrates a **Generative AI chatbot** built using:

* 🔗 LangChain
* ⚡ Groq (LLaMA3-70B ultra-fast inference)
* 🖥️ Streamlit UI

The goal is to show how to build a production-style GenAI app with proper structure, environment setup, and UI.

---

## 🧠 Architecture

![Architecture](screenshots/architecture.png)

---

## 💬 Chat UI

![Chat UI](screenshots/chat_ui.png)

---

## 🛠️ Tech Stack

* Python
* LangChain
* Groq API
* Streamlit
* dotenv

---

## ▶️ How to Run

### 1. Clone the repo

```bash
git clone https://github.com/yourusername/genai-chatbot-langchain-groq.git
cd genai-chatbot-langchain-groq
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Add your Groq API key

Create a `.env` file and copy from `.env.example`

```
GROQ_API_KEY=your_key_here
```

### 4. Run the app

```bash
streamlit run app.py
```

---

## 🎯 What this project demonstrates

* Using LLM via Groq for ultra-fast responses
* Prompt handling using LangChain
* Environment variable management
* Simple deployable UI for GenAI apps

---

## 📌 Future Improvements

* Add conversation memory
* Add RAG using documents
* Deploy on Streamlit Cloud

---
