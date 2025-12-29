from sentence_transformers import SentenceTransformer, util
import numpy as np

model = SentenceTransformer('all-MiniLM-L6-v2')

# Sample documents
documents = [
    "Dogs are allowed in the office on Fridays.",
    "Pets can come to work on Furry Fridays.",
    "Remote work policy allows 3 days from home."
]

embeddings = model.encode(documents)

sim_1_2 = np.dot(embeddings[0], embeddings[1])
sim_1_3 = np.dot(embeddings[0], embeddings[2])
sim_2_3 = np.dot(embeddings[1], embeddings[2])

print(f"Similarity between Doc 1 and Doc 2: {sim_1_2*100:.4f}")
print(f"Similarity between Doc 1 and Doc 3: {sim_1_3*100:.4f}")
print(f"Similarity between Doc 2 and Doc 3: {sim_2_3*100:.4f}")