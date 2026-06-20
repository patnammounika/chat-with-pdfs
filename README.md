# 📚 Chat with Multiple PDFs using AI

An intelligent document Q&A system that lets you upload multiple PDF files and have a natural conversation across all of them simultaneously. Powered by **LangChain**, **FAISS vector search**, and **OpenAI GPT-4o**.

---

## 🚀 Features

- 📤 Upload **multiple PDFs** at once
- 🧠 AI understands and remembers context across all documents
- 💬 Natural **conversational chat** with memory
- 📌 **Source references** shown for every answer
- ⚡ Fast retrieval using **FAISS vector database**
- 💡 Sample questions for quick start
- 📊 Live stats (PDFs loaded, questions asked)
- 🗑️ Clear chat and start fresh anytime

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| Frontend UI | Streamlit |
| AI Model | OpenAI GPT-4o |
| Embeddings | OpenAI text-embedding-ada-002 |
| Vector Store | FAISS (Facebook AI Similarity Search) |
| RAG Framework | LangChain |
| PDF Parsing | PyPDF2 |
| Memory | LangChain ConversationBufferMemory |
| Language | Python 3.10+ |

---

## 🏗️ Architecture

```
PDF Files → Text Extraction → Text Chunking → Embeddings
                                                    ↓
User Question → Embedding → FAISS Search → Top 4 Chunks
                                                    ↓
                              GPT-4o → Contextual Answer + Sources
```

---

## ⚙️ Setup & Installation

### 1. Clone the Repository
```bash
git clone https://github.com/patnammounika/chat-with-pdfs.git
cd chat-with-pdfs
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables
```bash
cp .env.example .env
```
Add your OpenAI API key in `.env`:
```
OPENAI_API_KEY=your_openai_api_key_here
```
> Get your key from: https://platform.openai.com/api-keys

### 5. Run the App
```bash
streamlit run app.py
```
Open your browser at `http://localhost:8501`

---

## 📁 Project Structure

```
chat-with-pdfs/
│
├── app.py              # Main Streamlit UI
├── pdf_processor.py    # PDF text extraction & chunking
├── vector_store.py     # FAISS vector store creation & loading
├── chat_engine.py      # LangChain conversational retrieval chain
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variable template
├── .gitignore          # Git ignore rules
└── README.md           # Project documentation
```

---

## 💡 How It Works

1. **Upload PDFs** — Multiple PDF files are uploaded via the sidebar
2. **Text Extraction** — PyPDF2 extracts text from every page of every PDF
3. **Chunking** — Text is split into overlapping chunks (1000 chars, 200 overlap)
4. **Embeddings** — Each chunk is converted to a vector using OpenAI embeddings
5. **FAISS Index** — Vectors are stored in a FAISS index for fast similarity search
6. **User Question** — Question is embedded and top 4 matching chunks are retrieved
7. **GPT-4o Answer** — Retrieved chunks + question are sent to GPT-4o for a final answer
8. **Sources Shown** — The exact text snippets used are displayed below the answer

---

## 📌 Future Improvements

- [ ] Support for DOCX and TXT files
- [ ] Multi-language support
- [ ] Export full chat history as PDF
- [ ] Deploy on Streamlit Cloud
- [ ] Add authentication for private documents
- [ ] Support for scanned PDFs using OCR

---

## 👩‍💻 Author

**Mounika Patnam**
Application Support Engineer | Python | AWS | GenAI
[LinkedIn](https://linkedin.com/in/mounika-patnam) | [GitHub](https://github.com/patnammounika)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
