import chromadb

# Create ChromaDB client
client = chromadb.PersistentClient(path="./chromadb_data")

# Create collection
collection = client.get_or_create_collection(
    name="mkdigitalmare"
)

# Read homepage content
with open("homepage.txt", "r", encoding="utf-8") as file:
    content = file.read()

# Split into chunks
chunk_size = 500
chunks = [
    content[i:i + chunk_size]
    for i in range(0, len(content), chunk_size)
]

# Store chunks
for index, chunk in enumerate(chunks):
    collection.add(
        documents=[chunk],
        ids=[f"chunk_{index}"]
    )

print(f"Stored {len(chunks)} chunks successfully!")