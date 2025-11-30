from flask import Flask, request
from datetime import datetime

app = Flask(__name__)

@app.route("/vapi", methods=["POST"])
def recevoir_infos():
    data = request.json
    print("Données reçues :", data)

    with open("rdv_logs.csv", "a") as f:
        f.write(f"{datetime.now()},{data.get('prenom')},{data.get('nom')},{data.get('numero')},{data.get('motif')}\n")

    return {"status": "reçu"}, 200

if __name__ == "__main__":
    app.run(port=5000)
