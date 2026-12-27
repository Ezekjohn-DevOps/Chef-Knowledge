import os
from flask import Flask, jsonify

app = Flask(__name__)
TIPS = ["Taste as you cook", "Keep your knife sharp", "Let meat rest before cutting"]

@app.route("/api/tips")
def tips():
    return jsonify(chef=os.getenv("CHEF_NAME", "Chef"), tips=TIPS)
