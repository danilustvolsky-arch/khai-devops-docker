"""Простий веб-застосунок для ДЗ №1 (Docker): показує версію і ім'я контейнера."""
import os
import socket

from flask import Flask, jsonify

app = Flask(__name__)
VERSION = os.environ.get("APP_VERSION", "dev")


@app.get("/")
def index():
    return jsonify(app="khai-devops-web", version=VERSION, host=socket.gethostname(),
                   deployed_by="Argo CD (GitOps)")


@app.get("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
