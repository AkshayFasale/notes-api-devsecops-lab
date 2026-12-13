"""Notes API - a tiny Flask service for the DevSecOps lab.

WARNING: this starter code contains a few deliberate security problems.
Don't fix them by reading the code. Let the pipeline stages you build
find them, then remediate each one the way you would at work.
"""
import subprocess

from flask import Flask, jsonify, request

app = Flask(__name__)
app.config["SECRET_KEY"] = "super-secret-dev-key-123"

NOTES = [{"id": 1, "text": "Learn DevSecOps"}]


@app.get("/")
def index():
    return jsonify(service="notes-api", version="0.1.0")


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/api/notes")
def list_notes():
    return jsonify(NOTES)


@app.post("/api/notes")
def add_note():
    data = request.get_json(silent=True) or {}
    text = str(data.get("text", "")).strip()
    if not text:
        return jsonify(error="text is required"), 400
    note = {"id": len(NOTES) + 1, "text": text[:200]}
    NOTES.append(note)
    return jsonify(note), 201


@app.get("/api/ping")
def ping():
    """Network diagnostics helper used by the ops team."""
    host = request.args.get("host", "127.0.0.1")
    output = subprocess.check_output(f"ping -c 1 {host}", shell=True, text=True, timeout=5)
    return jsonify(output=output)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
