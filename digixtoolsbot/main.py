from flask import Flask, jsonify, request

app = Flask(__name__)

# مسیر اصلی
@app.route("/")
def home():
    return jsonify({"message": "سلام! این اولین API منه با Flask"})

# مسیر با پارامتر
@app.route("/items/<int:item_id>", methods=["GET"])
def get_item(item_id):
    q = request.args.get("q")
    return jsonify({"item_id": item_id, "q": q})

# مسیر POST برای ارسال داده
@app.route("/add", methods=["POST"])
def add_item():
    data = request.json
    return jsonify({"received_data": data})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
