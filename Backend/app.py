from flask import Flask, request, jsonify
from flask_cors import CORS
from recommender import recommend_products

# create Flask app
app = Flask(__name__)

# allows the frontend to talk to backend
CORS(app)

# simple route to check if backend running
@app.route('/')
def home():
    return "Tayyabs streetwear recommender backend is working"

# route that handles reccomendation logic
@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.get_json()

    results = recommend_products(data)

    return jsonify(results)

# run the app
if __name__ == "__main__":
    app.run(debug=True)