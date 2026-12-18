<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0F2027,50:203A43,100:2C5364&height=150&section=header&text=RAG-Reader&fontSize=44&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Chat%20with%20any%20PDF%20or%20Word%20document%20using%20RAG&descAlignY=60&descSize=17"/>

![Python](https://img.shields.io/badge/Python-3.10-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-121212?style=for-the-badge)
![Groq](https://img.shields.io/badge/Groq-LLaMA_3.1-F55036?style=for-the-badge)
![HuggingFace](https://img.shields.io/badge/HuggingFace-Embeddings-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_Store-38BDF8?style=for-the-badge)

**Ask questions in plain English. Get answers grounded in your document — not the model's training data.**

</div>

---

## 📊 Results

| Metric | Score |
|---|---|
| RAGAS Faithfulness | **0.91** |
| RAGAS Context Precision | **0.94** |

Evaluated with RAGAS to measure how faithfully answers stick to the retrieved document context.

---

## 💡 What It Does

RAG-Reader lets you chat with any PDF or Word document. It retrieves the most relevant passages and generates answers using **only your document**, so responses stay accurate and verifiable.

**Key features**
- 📄 PDF & Word document support (PyPDF, Docx2txt loaders)
- 🔍 **Multi-query retrieval** — expands your question into related searches so "company" also finds "employer" and "work experience"
- 🧠 Local HuggingFace embeddings (`all-MiniLM-L6-v2`) — free, no API cost
- ⚡ Groq-hosted LLaMA 3.1 8B for fast generation
- 🎯 Grounded answers with RAGAS-measured faithfulness

---

## 📐 Architecture

```
PDF / Word document
        ↓
Document loading (PyPDF · Docx2txt)
        ↓
Chunking — split into overlapping passages
        ↓
Embeddings — HuggingFace all-MiniLM-L6-v2 (local)
        ↓
Vector store — ChromaDB
        ↓
Multi-query retrieval — expanded search over chunks
        ↓
Groq LLaMA 3.1 8B — answer grounded in retrieved context
        ↓
RAGAS evaluation — faithfulness · context precision
```

---

## ⚙️ Tech Stack

| Component | Technology |
|---|---|
| LLM | Groq — LLaMA 3.1 8B |
| Embeddings | HuggingFace — all-MiniLM-L6-v2 (local) |
| Vector Store | ChromaDB |
| Framework | LangChain |
| Evaluation | RAGAS |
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
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Configuration

```bash
cp .env.example .env
```

Add your Groq API key to `.env`:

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
Full path to your file: resume.pdf
Loaded 2 pages
Split into 6 chunks
Document is ready

You: what are my skills?
Answer: Based on the document, your skills include Python, PySpark,
SQL, TensorFlow, scikit-learn, AWS, GCP, BigQuery, and Airflow...

You: where did I work?
Answer: You worked at Airtel India as a Software Engineer
(Data Engineering) from October 2021 to February 2024...
```

---

## 🧠 Key Concepts

- **Embeddings** — text converted to vectors so meaning can be compared mathematically
- **Chunking** — splitting documents into passages for precise retrieval
- **Vector search** — finding semantically similar content by distance
- **Multi-query retrieval** — query expansion for higher recall
- **Grounded generation** — answers constrained to retrieved context, verified with RAGAS

---

## 🗺️ Roadmap

- Streamlit web UI
- Multi-document support
- Conversation memory
- Persistent vector store for large documents

---

<div align="center">

**Built by [Kiran Chowdary](https://github.com/KiranParitala95)** — Data Engineer & AI Engineer

[LinkedIn](https://www.linkedin.com/in/kiran-chowdary95) · [GitHub](https://github.com/KiranParitala95) · [Email](mailto:kiranchowdaryk2001@gmail.com)

</div>
