
from flask import Flask, send_file
from create_doc import create_document
import os

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h2>PDF to Word Converter</h2>
    <p>Click below to generate Word file from PDF</p>
    <a href='/generate'>Generate & Download</a>
    """

@app.route("/generate")
def generate():
    file = create_document()
    return send_file(file, as_attachment=True)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
