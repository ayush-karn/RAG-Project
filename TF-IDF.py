from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np

# Sample documents
documents = [
    "Office equipment policy and guidelines",
    "Office furniture guidelines and standards",
    "office travel policy and reimbursement"
]

# Create TF-IDF Vectorizer (lowercasing + tokenizing automatically)
vectorizer = TfidfVectorizer()

# Fit and transform the corpus
tfidf_matrix = vectorizer.fit_transform(documents)
print("TF-IDF Matrix:")
print(tfidf_matrix.toarray())

# Define query
query = "furniture"

# Transform query using the same vocabulary
query_vector = vectorizer.transform([query])
print("\nQuery TF-IDF Vector:")
print(query_vector.toarray())

# Compute cosine similarity between query and each document
cosine_similarities = (tfidf_matrix @ query_vector.T).toarray().flatten()
print("\nCosine Similarities:")
print(cosine_similarities)

# Show similarity scores
for doc, score in zip(documents, cosine_similarities):
    print(f"{doc} -> {score:.4f}")

# Optional: rank them
ranked_docs = sorted(zip(documents, cosine_similarities), key=lambda x: x[1], reverse=True)
print("\nRanked results:")
for doc, score in ranked_docs:
    print(f"{score:.4f} | {doc}")
