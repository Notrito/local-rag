RAG App - AI Question & Answer System
Retrieval Augmented Generation (RAG) application that allows you to ask questions about documents and get contextual answers using local LLMs.
🎯 What does it do?
This application searches for relevant information in a document database and generates answers using language models (Ollama).
📋 Requirements

Python 3.8+
Ollama installed and running locally
Language model downloaded in Ollama (e.g., gemma3:1b)

🚀 Installation
Step 1: Clone this repository
bashgit clone git@github.com:Notrito/local-rag.git
cd <folder-name>
Step 2: Install dependencies
bashpip install streamlit ollama chromadb sentence-transformers python-dotenv
```

**Step 3:** Create a `.env` file in the project root
```
LLM_MODEL=gemma3:1b
💻 Usage
Run the application:
bashstreamlit run app2.py
```

The app will open in your browser at `http://localhost:8501`

## 📁 Project Structure
```
├── app2.py          # Main Streamlit interface
├── chat.py          # Ollama communication management
├── database.py      # ChromaDB and embeddings management
├── prompts.py       # LLM prompt templates
├── .env            # Environment variables (create manually)
└── data/           # ChromaDB database folder
🔧 Configuration

LLM Model: Configurable in .env with LLM_MODEL
Database: ChromaDB stored in data/chromadb
Embedding Model: sentence-transformers/all-MiniLM-L6-v2

📝 Notes

Make sure Ollama is running before starting the app
First run may take time to download the embedding model
Reference documents (ROCKET and MultiROCKET) are included in the project


Built with ❤️ using Streamlit, Ollama, and ChromaDB