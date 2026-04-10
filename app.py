from flask import Flask, request, jsonify, render_template
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    income = int(data.get('income', 0))
    spending = data.get('spending', "")
    employment = data.get('employment', "")

    score = 50
    if income > 50000:
        score += 20
    if spending == "Low":
        score += 20
    if employment == "Employed":
        score += 10

    loan = "Approved ✅" if score > 60 else "Rejected ❌"

    if score < 40:
        investment = "💰 Savings & Fixed Deposits"
    elif score < 70:
        investment = "📈 Mutual Funds"
    else:
        investment = "🚀 Stocks & Crypto"

    return jsonify({"score": score, "loan": loan, "investment": investment})

@app.route('/tokens', methods=['POST'])
def tokens():
    data = request.get_json()
    amount = int(data.get('amount', 0))
    tokens = amount // 10
    return jsonify({"tokens": tokens})

@app.route('/blockchain_score', methods=['POST'])
def blockchain_score():
    data = request.get_json()
    score = data.get('score')
    user = data.get('name')
    return jsonify({
        "message": f"Score {score} for {user} recorded on blockchain!",
    })

if __name__ == '__main__':
    app.run(debug=True)