from flask import Flask, request, jsonify
import ollama
from flask_cors import CORS


app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

@app.route("/", methods=["POST"])
def respostaOllama():
    lerJson = request.get_json()
    pergunta = lerJson.get("pergunta")
    resposta = ollama.chat(model="gemma3", messages=[{"role": "user", "content": pergunta}])
    return jsonify({"resposta": resposta["message"]["content"]})

if (__name__ == "__main__"):
    app.run()