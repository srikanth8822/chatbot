import chromadb

client = chromadb.PersistentClient(path="./chromadb_data")

collection = client.get_collection("mkdigitalmare")

print("Total chunks:", collection.count())