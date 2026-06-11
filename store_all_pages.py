import chromadb

client = chromadb.PersistentClient(path="./chromadb_data")

collection = client.get_or_create_collection(
    name="mkdigitalmare"
)

with open("all_pages.txt", "r", encoding="utf-8") as f:
    content = f.read()

chunk_size = 500

chunks = [
    content[i:i+chunk_size]
    for i in range(0, len(content), chunk_size)
]

for i, chunk in enumerate(chunks):
    collection.add(
        documents=[chunk],
        ids=[f"all_chunk_{i}"]
    )

print(f"Stored {len(chunks)} chunks!")