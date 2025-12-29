RAG
cd rag-project
ls -la
cat requirements.txt
grep -r -i "holiday" .

uv venv venv
source venv/bin/activate

uv pip install -r requirements.txt

uv run python -c "import sklearn, pandas, numpy; print('All packages available')"


Embedding
uv pip install "sentence-transformers==2.2.2" "huggingface_hub<0.20" openai
uv run python -c "import sentence_transformers, openai; print('Embedding packages available')"
cd rag-project
uv run python semantic_search_demo.py


Vector
cd /home/lab-user/rag-project
source .venv/bin/activate
uv pip install sentence-transformers
uv pip install chromadb
uv run python -c "import chromadb; print('ChromaDB available')"
cd /home/lab-user/rag-project
uv pip install sentence-transformers
uv run python init_vectordb.py
cd /home/lab-user/rag-project
uv run python store_documents.py
cat vector_search_demo.py
cd /home/lab-user/rag-project
uv run python vector_search_demo.py
cd /home/lab-user/rag-project
uv run python save_vectordb.py
cd /home/lab-user/rag-project
uv run python check_persistence.py


chunking
uv run chunking_problem_demo.py
uv pip install langchain spacy
uv run basic_chunking.py 
uv run overlap_chunking.py 
uv run python sentence_chunking.py
uv run python chunked_search.py

RAG
uv run python complete_rag_demo.py 