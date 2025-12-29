from rank_bm25 import BM25Okapi

# Sample documents
documents = [
    "Office equipment policy and guidelines",
    "Office furniture guidelines and standards",
    "office travel policy and reimbursement"
]

# Tokenize documents
tokenized_docs = [doc.lower().split() for doc in documents]

# Create BM25 index
bm25 = BM25Okapi(tokenized_docs)

# Define query
query = "furniture"
tokenized_query = query.lower().split()

# Get BM25 scores for this query
query_scores = bm25.get_scores(tokenized_query)

# Display results
for doc, score in zip(documents, query_scores):
    print(f"{doc} -> {score:.4f}")
