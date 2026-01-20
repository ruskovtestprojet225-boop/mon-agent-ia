import os
from flask import Flask, request

app = Flask(__name__)

# Ce jeton servira à valider la connexion avec Facebook
VERIFY_TOKEN = "mon_agent_ia_secret"

@app.route('/')
def home():
    return "L'agent IA est en ligne !"

@app.route('/webhook', methods=['GET'])
def verify():
    if request.args.get("hub.verify_token") == VERIFY_TOKEN:
        return request.args.get("hub.challenge")
    return "Erreur de vérification", 403

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    print("Donnée reçue :", data)
    return "EVENT_RECEIVED", 200

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
