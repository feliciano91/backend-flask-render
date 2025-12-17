from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return {"status": "API Flask rodando"}

@app.route("/teste")
def teste():
    return jsonify({"msg": "Backend funcionando corretamente"})

if __name__ == "__main__":
    app.run(debug=True)
