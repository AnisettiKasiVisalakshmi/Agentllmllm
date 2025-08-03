from flask import Flask, request, jsonify
from flask_cors import CORS
from router import route_query

# Create Flask app
app = Flask(__name__)
CORS(app)  # enable CORS for frontend communication

@app.route("/chat", methods=["POST"])
def chat():
    try:
        # Get user question
        data = request.get_json()
        question = data.get("message", "").strip()

        if not question:
            return jsonify({"reply": "No question received.", "route": "Unknown"}), 400

        print(f"📩 Question received: {question}")

        # Call routing function to classify and process
        response, route_taken = route_query(question)

        # Normalize response
        if isinstance(response, dict) and "result" in response:
            reply_text = response["result"]
        else:
            reply_text = str(response)

        # Send back both response and source route
        return jsonify({
            "reply": reply_text,
            "route": route_taken
        })

    except Exception as e:
        print("❌ Error:", str(e))
        return jsonify({
            "reply": "Sorry, I couldn't process your question due to an error.",
            "route": "Error"
        }), 500

if __name__ == "__main__":
    app.run(debug=True)
