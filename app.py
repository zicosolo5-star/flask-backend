from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "🚀 Backend is running!"

# API تسجيل دخول
@app.route("/api/login", methods=["POST"])
def login():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    if username == "admin" and password == "123":
        return jsonify({"status": "success", "message": "Welcome back!"})
    else:
        return jsonify({"status": "error", "message": "Invalid credentials"}), 401

# API تجريبي للأوامر
@app.route("/api/order", methods=["POST"])
def order():
    data = request.json
    return jsonify({"status": "success", "order": data})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
