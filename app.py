# Deploy (from this folder):
#   zip app.zip app.py requirements.txt
#   az webapp deploy -g rg-lab2-26120137 -n app-lab2-26120137 --src-path app.zip --type zip
import os, socket, datetime
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    name = os.environ.get("STUDENT_NAME", "Unknown student")
    return f"<h1>Cloud Lab 2 (v2) - {name}</h1><p>Served by PaaS host: {socket.gethostname()}</p>"

@app.route("/health")
def health():
    return jsonify(status="ok", time=datetime.datetime.now(datetime.timezone.utc).isoformat())
