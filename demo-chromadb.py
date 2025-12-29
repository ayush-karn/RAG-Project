import chromadb

client = chromadb.Client()

collection = client.create_collection(name="policies")

# add 3 policies
policies = [
    "Dogs are allowed in the office on Fridays.",
    "Pets can come to work on Furry Fridays.",
    "Remote work policy allows 3 days from home."
]

for i, policy in enumerate(policies):
    collection.add(
        documents=[policy],
        metadatas={"source": f"policy_{i+1}"},
        ids=[f"policy_{i+1}"]
    )

query = "pets in office"
results = collection.query(
    query_texts=[query],
    n_results=3
)
for doc, score in zip(results['documents'][0], results['distances'][0]):
    print(f"{doc} -> {score:.4f}")