# Generative AI – Learning & Projects 🚀

Welcome to my **Generative AI Repository**! This repository documents my learning journey in Generative AI, Large Language Models (LLMs), LangChain, Retrieval-Augmented Generation (RAG), and related technologies.

My goal is to understand how Generative AI works and build practical AI-powered applications using Python and modern AI frameworks.

## 🎯 Learning Objectives

- Understand the fundamentals of Generative AI and Large Language Models.
- Learn how LLMs process and generate human-like text.
- Explore prompt engineering and structured outputs.
- Work with LangChain and its core components.
- Understand embeddings and vector databases.
- Build Retrieval-Augmented Generation (RAG) applications.
- Develop AI-powered applications using APIs and open-source models.

## 🧠 Topics Covered

### 1. Generative AI Fundamentals
- Introduction to Generative AI
- Large Language Models (LLMs)
- Tokens and Tokenization
- Temperature and Model Parameters
- Prompt Engineering

### 2. LangChain
- Chat Models
- Prompt Templates
- Output Parsers
- Document Loaders
- Text Splitters
- Embeddings
- Vector Stores
- Retrievers
- Runnables and LCEL
- Chat History and Memory

### 3. Embeddings & Vector Databases
- Understanding Text Embeddings
- Semantic Search
- Hugging Face Embeddings
- Chroma Vector Database
- Similarity Search
- Maximum Marginal Relevance (MMR)

### 4. Retrieval-Augmented Generation (RAG)
- Understanding RAG Architecture
- PDF Document Loading
- Text Chunking
- Generating Embeddings
- Storing Vectors in ChromaDB
- Retrieving Relevant Context
- Generating Context-Aware Responses

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| LangChain | LLM Application Framework |
| Google Gemini | Large Language Model |
| Hugging Face | Embedding Models |
| ChromaDB | Vector Database |
| Sentence Transformers | Text Embeddings |
| uv | Python Package Management |
| VS Code | Development Environment |

## 📂 Repository Structure

```text
Generative-AI/
│
├── ChatModels/
│
├── PromptTemplates/
│
├── OutputParsers/
│
├── DocumentLoaders/
│
├── TextSplitters/
│
├── Embeddings/
│
├── Retrievers/
│
├── RAG Project/
│   ├── document loaders/
│   ├── chroma_db/
│   ├── main.py
│   └── .env
│
├── pyproject.toml
├── uv.lock
└── README.md
```

*Note: The structure represents the organization of the learning repository; adjust folder names to match your actual project.*

## ⚙️ Installation & Setup

**1. Clone the repository**

```bash
git clone https://github.com/zamman365-glitch/Generative-AI-.git
```

**2. Navigate to the project**

```bash
cd Generative-AI-
```

**3. Create a virtual environment**

```bash
uv venv
```

**4. Install dependencies**

```bash
uv sync
```

**5. Configure environment variables**

Create a `.env` file:

```env
GOOGLE_API_KEY=your_google_api_key
```

Never upload your API keys or `.env` file to GitHub.

## 🚀 Featured Project: PDF-Based RAG Application

Built a Retrieval-Augmented Generation application that allows users to ask questions about PDF documents and receive context-aware answers.

**Workflow:**

1. Load PDF documents using PyPDFLoader.
2. Split documents into smaller chunks.
3. Generate embeddings using Hugging Face.
4. Store embeddings in ChromaDB.
5. Retrieve relevant document chunks using MMR.
6. Pass retrieved context to Google Gemini.
7. Generate answers based on the document context.

**Key Features:**
- PDF-based question answering.
- Semantic document retrieval.
- Local Hugging Face embeddings.
- Persistent Chroma vector storage.
- Context-aware AI responses.

## 📚 Learning Approach

This repository is continuously evolving as I explore new concepts, experiment with different models, and develop practical Generative AI applications.

My focus is on learning by building, understanding the underlying concepts, and implementing real-world use cases.

## 👨‍💻 About Me

I am an engineering student passionate about Artificial Intelligence, Machine Learning, Data Science, and Generative AI.

Currently exploring:
- Generative AI & LLMs
- LangChain & RAG
- Python and Machine Learning
- AI-powered application development

## 🤝 Connect With Me

- **GitHub:** [zamman365-glitch](https://github.com/zamman365-glitch)
- **LinkedIn:** Add your LinkedIn profile URL here.

---

⭐ If you find this repository useful, feel free to explore and share your feedback!

**Learning. Building. Experimenting. Growing with AI.**
