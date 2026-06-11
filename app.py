from flask import Flask, render_template, request, jsonify
import chromadb
import ollama

app = Flask(__name__)

client = chromadb.PersistentClient(path="./chromadb_data")
collection = client.get_collection("mkdigitalmare")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    question = request.json["message"]

    results = collection.query(
        query_texts=[question],
        n_results=1
    )

    context = results["documents"][0][0]

    prompt = f"""
You are MK DigitalMare Website Assistant.

Answer only from the context.

Context:
{context}

Question:
{question}
"""

    response = ollama.chat(
        model="mistral:latest",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return jsonify({
        "answer": response["message"]["content"]
    })


if __name__ == "__main__":
    app.run(debug=True)