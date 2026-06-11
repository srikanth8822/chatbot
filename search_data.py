import chromadb

client = chromadb.PersistentClient(path="./chromadb_data")

collection = client.get_collection(
    name="mkdigitalmare"
)

query = "What services does MK Digitalmare provide?"

results = collection.query(
    query_texts=[query],
    n_results=3
)

print("\nQUESTION:")
print(query)

print("\nTOP MATCHES:\n")

for doc in results["documents"][0]:
    print("=" * 50)
    print(doc)
    print("=" * 50)