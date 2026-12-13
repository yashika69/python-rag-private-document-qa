
# Document-Based Question Answering System Using RAG

## 1. Project Overview

This project implements a Retrieval-Augmented Generation (RAG) system using Python. It allows users to ask questions about private PDF documents and receive answers grounded in the document's content.

The system extracts and cleans PDF text, divides it into overlapping chunks, converts the chunks into vector embeddings, and stores them in ChromaDB. When a user asks a question, the system retrieves the most relevant chunks and uses Google's Gemini API to generate a context-based answer.

If the document does not contain sufficient relevant information, the system returns an appropriate fallback response.

## 2. Objectives

- Extract text from PDF documents.
- Clean extracted text using text-processing techniques.
- Split text into contextually meaningful chunks using a sliding-window strategy.
- Generate vector embeddings using Sentence Transformers.
- Store and search document embeddings using ChromaDB.
- Retrieve the top 3 relevant chunks for a user query.
- Generate grounded answers using Gemini.
- Return source page information for answers.
- Avoid answering questions when relevant document evidence is unavailable.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| PyMuPDF | PDF text extraction |
| NLTK | Sentence tokenization |
| Sentence Transformers | Text embeddings |
| all-MiniLM-L6-v2 | Embedding model |
| ChromaDB | Vector database |
| Google Gemini API | Answer generation |
| python-dotenv | Environment variable management |

## 4. Project Structure

```text
rag-assignment/
│
├── data/
│   ├── cci_comprehensive_sample_report_60_pages.pdf
│   └── processed_chunks.json
│
├── src/
│   ├── pdf_extractor.py
│   ├── text_cleaner.py
│   ├── text_chunker.py
│   ├── prepare_data.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── gemini_service.py
│   └── rag_pipeline.py
│
├── chroma_db/
├── venv/
├── .env
├── .gitignore
└── README.md
```

## 5. System Workflow

1. PDF text extraction using PyMuPDF.
2. Text cleaning and preprocessing.
3. Sentence-aware chunking with a 500-word target and approximately 100-word overlap.
4. Embedding generation using Sentence Transformers.
5. Storage of document chunks and embeddings in ChromaDB.
6. Semantic retrieval of the top 3 relevant chunks.
7. Context-based answer generation using Gemini.
8. Display of answers with source page information.

## 6. Installation and Setup

### Step 1: Clone or download the project

Open the project directory in your terminal.

### Step 2: Create a virtual environment

```bash
python3 -m venv venv
```

### Step 3: Activate the environment

```bash
source venv/bin/activate
```

### Step 4: Install dependencies

```bash
pip install pymupdf nltk sentence-transformers chromadb python-dotenv google-genai
```

### Step 5: Configure the Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

Do not share or upload your actual API key.

## 7. Running the Project

Run the following commands from the project root with the virtual environment activated.

### Prepare document data

```bash
python src/prepare_data.py
```

### Create the vector database

```bash
python src/vector_store.py
```

### Run the RAG pipeline

```bash
python src/rag_pipeline.py
```

Enter or update the question in the `question` variable inside `rag_pipeline.py`.

## 8. Sample Testing

The system was tested using the fictional Community Care Initiative (CCI) sample report.

### Test 1: Community health camp locations

**Question:**

Which four locations hosted CCI's community health camps?

**Result:**

Gannavaram, Kankipadu, Nunna, and Poranki.

### Test 2: Financial information

**Question:**

How much money did CCI receive in donations and grants?

**Result:**

CCI received ₹4,20,000 in total donations and grants.

**Sources:** Pages 20–25 and Pages 1–4.

### Test 3: Unsupported question

**Question:**

What is the population of Japan?

**Result:**

The document does not contain enough information to answer this question.

This demonstrates the system's fallback behavior when relevant evidence is not retrieved.

## 9. Key Features

- PDF-based knowledge extraction.
- Sentence-aware overlapping chunking.
- Semantic similarity search.
- Top-3 context retrieval.
- Gemini-powered answer generation.
- Source page tracking.
- Fallback response for unsupported questions.
- Persistent vector storage.

## 10. Limitations

- The current implementation uses a sample PDF document.
- The question is currently configured in the Python script rather than through a web interface.
- Retrieval quality depends on chunking, embeddings, and the relevance threshold.
- Gemini API availability and usage limits may affect answer generation.
- The system's grounding instructions reduce unsupported answers but cannot guarantee that every generated answer is correct.

## 11. Conclusion

This project demonstrates an end-to-end Retrieval-Augmented Generation pipeline for document-based question answering. It combines PDF processing, NLP, vector embeddings, semantic retrieval, and LLM-based generation to provide answers grounded in private document data with source references.
