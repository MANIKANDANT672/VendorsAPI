from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "Vendor API is running successfully!"


MOCK_VENDORS = [
    {"id": "v4", "name": "Royal Event Decor", "rating": 9.1, "category": "Decorator", "price": 4000, "location": "London"},
    {"id": "v5", "name": "Fun Beat Entertainment", "rating": 8.8, "category": "Entertainment", "price": 20000, "location": "London"},
    {"id": "v1", "name": "Elite Catering Services", "rating": 9.0, "category": "Caterer", "price": 2000, "location": "New York"},
    {"id": "v2", "name": "Grand Palace Venue", "rating": 9.4, "category": "Venue", "price": 13000, "location": "New York"},
    {"id": "v3", "name": "Flash Moments Photography", "rating": 9.6, "category": "Photographer", "price": 2000, "location": "London"},
    {"id": "v6", "name": "Spice Route Caterers", "rating": 8.9, "category": "Caterer", "price": 10000, "location": "Bangalore"},
    {"id": "v7", "name": "Silicon City Convention Hall", "rating": 9.2, "category": "Venue", "price": 22000, "location": "Bangalore"},
    {"id": "v8", "name": "Pixel Craft Studios", "rating": 9.0, "category": "Photographer", "price": 5000, "location": "Bangalore"},
    {"id": "v9", "name": "Elegant Blooms Decor", "rating": 8.7, "category": "Decorator", "price": 2500, "location": "Bangalore"},
    {"id": "v10", "name": "Live Vibes Entertainment", "rating": 8.6, "category": "Entertainment", "price": 2500, "location": "Bangalore"},
    {"id": "v11", "name": "Mumbai Tadka Catering", "rating": 9.1, "category": "Caterer", "price": 3000, "location": "Mumbai"},
    {"id": "v12", "name": "Sea View Wedding Venue", "rating": 9.5, "category": "Venue", "price": 35000, "location": "Mumbai"},
    {"id": "v13", "name": "Lensman Photography", "rating": 8.9, "category": "Photographer", "price": 25000, "location": "Mumbai"},
    {"id": "v14", "name": "Royal Mandap Decorators", "rating": 9.0, "category": "Decorator", "price": 3500, "location": "Mumbai"},
    {"id": "v15", "name": "Bollywood Beats Entertainment", "rating": 9.3, "category": "Entertainment", "price": 6000, "location": "Mumbai"},
    {"id": "v16", "name": "Singapore Gourmet Catering", "rating": 9.4, "category": "Caterer", "price": 2500, "location": "Singapore"},
    {"id": "v17", "name": "Marina Bay Event Venue", "rating": 9.6, "category": "Venue", "price": 3500, "location": "Singapore"},
    {"id": "v18", "name": "Skyline Photo House", "rating": 9.2, "category": "Photographer", "price": 2500, "location": "Singapore"},
    {"id": "v19", "name": "Luxury Line Decor", "rating": 9.1, "category": "Decorator", "price": 3000, "location": "Singapore"},
    {"id": "v20", "name": "Star Performers SG", "rating": 8.8, "category": "Entertainment", "price": 2000, "location": "Singapore"},
]


@app.route("/api/vendors", methods=["GET"])
def vendors():
    category = request.args.get("category", "all").lower()
    location = request.args.get("location", "all").lower()

    results = MOCK_VENDORS

    if category != "all":
        results = [v for v in results if v["category"].lower() == category]

    if location != "all":
        results = [v for v in results if v["location"].lower() == location]

    return jsonify(results)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
