# RAG-Reader

![Python](https://img.shields.io/badge/Python-3.10-3776AB?style=flat&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-0.2-121212?style=flat)
![Groq](https://img.shields.io/badge/Groq-LLaMA3-F55036?style=flat)
![HuggingFace](https://img.shields.io/badge/HuggingFace-Embeddings-FFD21F?style=flat)

> A small RAG project built to understand Retrieval Augmented Generation from the ground up.

---

## 💡 What It Does

RAG-Reader lets you chat with any PDF or Word document.
Ask questions in plain English and get answers pulled directly from your document — not from the model's training data.

---

## 📐 How It Works

```
You provide a PDF or Word file
        ↓
Document is split into chunks
        ↓
Chunks converted to embeddings (HuggingFace — free, runs locally)
        ↓
Stored in memory (no files written to disk)
        ↓
You ask a question
        ↓
Multi-query search finds the most relevant chunks
        ↓
Groq LLM answers using only your document
```

---

## ⚙️ Tech Stack

| Component | Technology |
|---|---|
| LLM | Groq — LLaMA 3.1 8B (free) |
| Embeddings | HuggingFace — all-MiniLM-L6-v2 (free, local) |
| Vector Search | In-memory (no database needed) |
| Framework | LangChain |
| Document Loaders | PyPDF, Docx2txt |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- Free Groq API key from [console.groq.com](https://console.groq.com)

### Installation

```bash
git clone https://github.com/KiranParitala95/RAG-Reader.git
cd RAG-Reader
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Configuration

```bash
cp .env.example .env
```

Open `.env` and add your Groq API key:

```
GROQ_API_KEY=your_key_here
```

### Run

```bash
python app.py
```

---

## 💬 Example Usage

```
Document type (pdf / word): pdf
Full path to your file: C:\Users\you\Documents\resume.pdf
Loaded 2 pages
Split into 6 chunks
Document is ready

What details do you want? Type 'quit' to exit.

You: what are my skills
Answer: Based on the document, your skills include Python, PySpark,
SQL, TensorFlow, scikit-learn, AWS, GCP, BigQuery, and Airflow...

You: where did i work
Answer: You worked at Airtel as a Software Engineer (Data Engineering)
from October 2021 to February 2024, and as a Graduate Teaching
Assistant at Cleveland State University from January 2026...
```

---

## 🧠 What I Learned Building This

- **Embeddings** — how text is converted to numbers so meaning can be compared
- **Chunking** — why splitting documents into small pieces makes search more accurate
- **Vector search** — how similar content is found using number distances
- **Multi-query retrieval** — searching with related terms so "company" also finds "employer" and "work experience"
- **Prompt engineering** — how the context and question are combined before the LLM answers

---

## 🐛 Known Issues / Things I'd Add Next

- Add a web UI using Streamlit so it runs in the browser
- Support multiple documents at once
- Add conversation memory so it remembers previous questions
- Persist the vector store so large documents don't need to re-process every run

---

## 📬 Questions? Let's Talk

**Kiran Paritala** — Data Engineer
[LinkedIn](https://www.linkedin.com/in/kiran-chowdary95) · [GitHub](https://github.com/KiranParitala95) · [Email](mailto:kiranparitala95@gmail.com)
