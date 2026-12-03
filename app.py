from flask import Flask, jsonify

app = Flask(__name__)

VERSION = "1.0"

@app.route("/")
def home():
    return f"""
    <!DOCTYPE html>
    <html lang="fr">
    <head>
        <meta charset="UTF-8">
        <title>Mon Application CI/CD</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background: #eef2f7;
                text-align: center;
                padding-top: 100px;
            }}
            .container {{
                background: white;
                max-width: 600px;
                margin: auto;
                padding: 40px;
                border-radius: 15px;
                box-shadow: 0 4px 15px #ccc;
            }}
            h1 {{ color: #2563eb; }}
            .status {{ color: green; font-weight: bold; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Bienvenue dans mon projet CI/CD !</h1>
            <p>Application Python avec Flask.</p>
            <p class="status">Application en fonctionnement</p>
            <p>Version : {VERSION}</p>
            <p>Jenkins + Docker + Kubernetes</p>
        </div>
    </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "version": VERSION
    }), 200

@app.route("/api/version")
def version():
    return jsonify({"version": VERSION})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)