import os
from flask import Flask

app = Flask(__name__)

@app.route('/')
def build_info():
    return "Pipeline Status: SUCCESS V2! Deployed via Cloud Build & Artifact Registry.\n", 200

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
