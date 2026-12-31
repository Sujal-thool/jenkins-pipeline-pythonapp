
from flask import Flask, jsonify
import socket
import os

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Jenkins CI/CD Demo</title>
        <style>
            body {
                background: #0f172a;
                color: white;
                font-family: Arial;
                text-align: center;
                padding-top: 100px;
            }
            h1 { color: #38bdf8; }
            .status { color: #22c55e; }
        </style>
    </head>
    <body>
        <h1>Jenkins CI/CD Pipeline</h1>
        <h2>Python Flask Application</h2>
        <h3 class="status">Deployment Successful!</h3>
        <p>Application Version: 1.0.0</p>
        <p>Deployed using Jenkins</p>
    </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    }), 200

@app.route("/info")
def info():
    return jsonify({
        "application": "Jenkins Demo",
        "version": "1.0.0",
        "hostname": socket.gethostname(),
        "environment": os.getenv("APP_ENV", "development")
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
