# Research Assistant AI

A fully local AI-powered research assistant that uses Retrieval-Augmented Generation (RAG) to analyze PDF documents, answer questions, summarize research papers, and compare multiple documents.

Built with Python, Streamlit, ChromaDB, Sentence Transformers, and Ollama, the application runs locally without relying on paid LLM APIs.

## Features

- **PDF Processing:** Extract text and page information from uploaded research papers.
- **Semantic Search:** Find relevant information using vector embeddings.
- **Question Answering:** Ask questions about your documents and receive context-aware answers.
- **Source Citations:** Identify the PDF pages used to generate answers.
- **Document Summarization:** Generate concise summaries of research papers.
- **Paper Comparison:** Compare multiple research papers to identify similarities and differences.
- **Local AI Inference:** Generate responses using locally hosted language models through Ollama.

*Note: Features are being implemented incrementally.*

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application |
| Streamlit | Interactive web interface |
| PyMuPDF | PDF text extraction |
| Sentence Transformers | Text embeddings |
| ChromaDB | Vector database |
| Ollama | Local LLM inference |
| Qwen 2.5 3B | Language model |
| Plotly | Data visualization |
| Pytest | Testing |

## Architecture

```text
              PDF Documents
                    |
                    v
              PDF Processing
                    |
                    v
               Text Extraction
                    |
                    v
                Text Chunking
                    |
                    v
             Sentence Transformers
                    |
                    v
               Vector Embeddings
                    |
                    v
                ChromaDB
                    |
          User Question
                    |
                    v
             Semantic Retrieval
                    |
                    v
             Relevant Context
                    |
                    v
              Ollama + Qwen
                    |
                    v
             Generated Answer
                    |
                    v
             Page Citations
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/BuiltByHarshil/Research-Assistant.git
cd Research-Assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Download Ollama from:

https://ollama.com/download

Pull the language model:

```bash
ollama pull qwen2.5:3b
```

Make sure Ollama is running before starting the application.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Project Structure

```text
Research-Assistant/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
│
├── src/
│   ├── pdf_processor.py
│   ├── text_chunker.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── rag_pipeline.py
│   ├── summarizer.py
│   └── paper_comparison.py
│
├── utils/
│   └── helpers.py
│
├── data/
│   ├── uploads/
│   └── chroma_db/
│
├── assets/
│   ├── screenshots/
│   └── architecture.png
│
└── tests/
    ├── test_pdf_processor.py
    └── test_retriever.py
```

## Local AI Models

The project uses Ollama for local language model inference.

Default model:

- **Qwen 2.5 3B Instruct**

Embedding model:

- **all-MiniLM-L6-v2**

Models are downloaded separately and are not included in the Git repository.

## Privacy

- Documents are processed locally.
- Vector embeddings are stored locally.
- Language model inference runs through Ollama.
- No external LLM API key is required.
- Uploaded documents and generated vector database files should remain excluded from version control.

## Future Improvements

- Support for additional document formats.
- Improved retrieval and reranking.
- Research paper metadata extraction.
- More advanced multi-document reasoning.
- Research insights and interactive visualizations.
- Evaluation of retrieval quality and answer accuracy.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

**Author:** [BuiltByHarshil](https://github.com/BuiltByHarshil)