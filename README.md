# 🤖 AI Company Knowledge Chatbot (Groq Powered ⚡ Fast Version)

## 📌 Overview

This project is an AI-powered chatbot that allows users to interact with company data (CSV/PDF) using natural language queries. It uses a Retrieval-Augmented Generation (RAG) pipeline to provide accurate and context-aware answers.

The chatbot is optimized for **high performance and low latency** using Groq LLM and FastEmbed embeddings.

---

## 🚀 Features

* 📁 Upload CSV or PDF files
* 💬 Ask questions in natural language
* ⚡ Ultra-fast responses using Groq LLM
* 🧠 Context-aware answers using RAG
* 🔍 Semantic search with FAISS
* ⚡ Optimized embeddings (FastEmbed)
* 🎯 Clean UI using Streamlit

---

## 🛠️ Tech Stack

* **Frontend:** Streamlit
* **LLM:** Groq (LLaMA 3.1 - Instant)
* **Embeddings:** FastEmbed (high-speed)
* **Vector Database:** FAISS
* **Framework:** LangChain
* **Language:** Python

---

## 📂 Project Structure

```
AI-Company-Chatbot/
│
├── app.py                # Main Streamlit app
├── requirements.txt     # Dependencies
├── .env                 # API keys (not uploaded)
└── README.md            # Documentation
```

---

## ⚙️ Installation

### 1. Clone the repository

```
git clone https://github.com/your-username/AI-Company-Chatbot.git
cd AI-Company-Chatbot
```

---

### 2. Create virtual environment

```
conda create -n groq_env python=3.11 -y
conda activate groq_env
```

---

### 3. Install dependencies

```
pip install -r requirements.txt
pip install langchain-groq fastembed
```

---

## 🔑 Environment Variables

Create a `.env` file:

```
GROQ_API_KEY=your_api_key_here
```

---

## ▶️ Run the Application

```
python -m streamlit run app.py
```

Open in browser:

```
http://localhost:8501
```

---

## 🧠 How It Works

1. User uploads CSV/PDF file
2. Data is split into smaller chunks
3. Fast embeddings are generated using FastEmbed
4. Data stored in FAISS vector database
5. Relevant chunks retrieved using semantic search
6. Groq LLM generates accurate answers

---

## ⚡ Performance Optimization

* Replaced HuggingFace embeddings with **FastEmbed (5x faster)**
* Reduced chunk size for faster processing
* Limited retrieved documents (k=1)
* Used Groq instant model for low latency

---

## 📊 Use Cases

* Company knowledge assistant
* Sales & report analysis chatbot
* Document Q&A system
* Internal business insights

---

## 🎯 Future Enhancements

* 💬 Chat history (memory)
* 🎨 Advanced UI improvements
* 📊 Excel file support
* 🌐 Deployment (Streamlit Cloud / Render)

---

## 👩‍💻 Author

**Priya Singh**
AI / ML Enthusiast | Data Analyst | Generative AI Developer

---

## ⚠️ Note

* Do not upload `.env` file to GitHub
* Keep API keys secure

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!
