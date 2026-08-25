from flask import Flask, request, jsonify
from flask_cors import CORS
import pyrebase

app = Flask(__name__)
CORS(app)

# ---------------- 在此貼上你的Firebase設定 ----------------
config = {
  "apiKey": "你的apiKey",
  "authDomain": "你的authDomain",
  "databaseURL": "你的databaseURL",
  "projectId": "你的projectId",
  "storageBucket": "你的storageBucket",
  "messagingSenderId": "你的messagingSenderId",
  "appId": "你的appId"
}

firebase = pyrebase.initialize_app(config)
db = firebase.database()

@app.route("/checkin", methods=["POST"])
def checkin():
    data = request.get_json()
    username = data["name"]
    db.child("users").child(username).update({"studied": True})
    return jsonify({"message": "Check‑in successful"})

@app.route("/getstatus/<username>", methods=["GET"])
def get_status(username):
    user_data = db.child("users").child(username).get().val()
    if user_data is None:
        return jsonify({"studied": False})
    return jsonify(user_data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
