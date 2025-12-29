# RAG Project - Retrieval-Augmented Generation Workshop

A comprehensive hands-on workshop demonstrating various aspects of Retrieval-Augmented Generation (RAG) systems, including different search methods, chunking strategies, and vector database implementations.

## 🌟 Features

This project demonstrates:

- **Multiple Search Methods**
  - TF-IDF (Term Frequency-Inverse Document Frequency)
  - BM25 (Best Match 25)
  - Vector/Semantic Search using embeddings
  - Hybrid Search (combining keyword and semantic search)

- **Document Chunking Strategies**
  - Basic chunking
  - Sentence-based chunking
  - Overlap chunking for better context preservation

- **Vector Database Integration**
  - ChromaDB implementation
  - Document storage and retrieval
  - Persistence and backup capabilities

- **Complete RAG Pipeline**
  - Document loading and preprocessing
  - Embedding generation
  - Query processing
  - Context-aware retrieval
  - Response generation

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## 🚀 Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/rag-project.git
cd rag-project
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## 📁 Project Structure

```
rag-project/
├── complete_rag_demo.py         # Complete RAG pipeline demonstration
├── semantic_search_demo.py      # Semantic search implementation
├── vector_search_demo.py        # Vector search examples
├── hybrid_search.py             # Hybrid search combining methods
│
├── TF-IDF.py                    # TF-IDF implementation
├── BM-25.py                     # BM25 implementation
├── dot-product.py               # Dot product similarity
│
├── tfidf_search.py              # TF-IDF search demo
├── bm25_search.py               # BM25 search demo
├── keyword_limitation_demo.py   # Keyword search limitations
│
├── basic_chunking.py            # Basic chunking strategies
├── sentence_chunking.py         # Sentence-based chunking
├── overlap_chunking.py          # Overlapping chunk implementation
├── chunking_problem_demo.py     # Chunking challenges demo
│
├── demo-chromadb.py             # ChromaDB basics
├── init_vectordb.py             # Vector DB initialization
├── save_vectordb.py             # Vector DB persistence
├── store_documents.py           # Document storage
├── check_persistence.py         # Persistence verification
├── vectordb_concepts_demo.py    # Vector DB concepts
│
├── compare_methods.py           # Compare different search methods
├── utils.py                     # Common utilities
│
├── techcorp-docs/               # Sample documents for testing
│   ├── customer-faqs/
│   ├── employee-handbook/
│   ├── meeting-notes/
│   └── product-specs/
│
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## 🎯 Usage

### Running the Complete RAG Demo

The complete RAG demo showcases the full pipeline:

```bash
python complete_rag_demo.py
```

### Search Method Demos

Try different search approaches:

```bash
# TF-IDF search
python tfidf_search.py

# BM25 search
python bm25_search.py

# Semantic search
python semantic_search_demo.py

# Hybrid search
python hybrid_search.py
```

### Chunking Strategies

Explore different chunking methods:

```bash
# Basic chunking
python basic_chunking.py

# Sentence-based chunking
python sentence_chunking.py

# Overlap chunking
python overlap_chunking.py
```

### Vector Database Operations

Work with ChromaDB:

```bash
# Initialize vector database
python init_vectordb.py

# Store documents
python store_documents.py

# Check persistence
python check_persistence.py
```

### Compare Methods

Compare different search methods side-by-side:

```bash
python compare_methods.py
```

## 🔍 Key Concepts Covered

### 1. Search Methods

- **TF-IDF**: Statistical measure of word importance in documents
- **BM25**: Probabilistic ranking function for text relevance
- **Vector Search**: Semantic similarity using embeddings
- **Hybrid Search**: Combining keyword and semantic approaches

### 2. Chunking Strategies

- **Fixed-size chunking**: Simple splitting based on character count
- **Sentence chunking**: Respecting natural language boundaries
- **Overlap chunking**: Maintaining context across chunks

### 3. Vector Databases

- Efficient storage and retrieval of embeddings
- Similarity search at scale
- Persistence and data management

### 4. RAG Pipeline

- Document ingestion and preprocessing
- Embedding generation using sentence-transformers
- Query processing and retrieval
- Context augmentation for better responses

## 📚 Sample Documents

The project includes sample documents in the `techcorp-docs/` directory:

- **Customer FAQs**: General customer questions
- **Employee Handbook**: Benefits, policies, and guidelines
- **Meeting Notes**: Product planning and reviews
- **Product Specs**: Technical specifications

## 🛠️ Technologies Used

- **ChromaDB**: Vector database for embeddings
- **Sentence Transformers**: Pre-trained embedding models
- **scikit-learn**: TF-IDF implementation
- **rank-bm25**: BM25 algorithm
- **LangChain**: Text splitting utilities
- **NumPy**: Numerical computations
- **Pandas**: Data manipulation

## 📖 Learning Path

1. Start with basic search methods (`TF-IDF.py`, `BM-25.py`)
2. Understand chunking strategies (`basic_chunking.py`, `overlap_chunking.py`)
3. Explore vector databases (`demo-chromadb.py`, `init_vectordb.py`)
4. Compare different approaches (`compare_methods.py`)
5. See the complete pipeline (`complete_rag_demo.py`)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

See [CONTRIBUTING.md](CONTRIBUTING.md) for more details.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Sentence Transformers team for the embedding models
- ChromaDB team for the vector database
- The open-source community for the amazing tools

## 📞 Contact

For questions or feedback, please open an issue on GitHub.

---

**Happy RAG Building!** 🚀
