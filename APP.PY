from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return "Backend is working!"

@app.route('/contact', methods=['POST'])
def contact():
    data = request.json

    print("Name:", data.get("name"))
    print("Email:", data.get("email"))
    print("Message:", data.get("message"))

    return jsonify({"message": "Message received successfully"})

if __name__ == "__main__":
    app.run(debug=True)