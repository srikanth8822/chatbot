import chromadb
import ollama

client = chromadb.PersistentClient(path="./chromadb_data")

collection = client.get_collection("mkdigitalmare")

print("MK DigitalMare Chatbot Ready!")

while True:

    question = input("\nAsk Question (type exit to quit): ")

    if question.lower() == "exit":
        print("Chatbot stopped.")
        break

    results = collection.query(
        query_texts=[question],
        n_results=5
    )

    context = "\n".join(results["documents"][0])

    prompt = f"""
You are MK DigitalMare Website Assistant.

Use ONLY the information provided in the context.

If the answer is not available in the context, reply:

I couldn't find that information on the website.

Context:
{context}

Question:
{question}
"""

    response = ollama.chat(
        model="mistral",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    print("\n" + "=" * 60)
    print("ANSWER")
    print("=" * 60)
    print(response["message"]["content"])